import wx
import wxPlotPanel
import numpy as np
#
# Panels for plots
#
class PlotPanels ( wx.Panel ):

	def __init__( self, parent, plotPanelsParameters, id = wx.ID_ANY, pos = wx.DefaultPosition, size = wx.DefaultSize, style = wx.TAB_TRAVERSAL, name = wx.EmptyString ):
		wx.Panel.__init__ ( self, parent, id = id, pos = pos, size = size, style = style, name = name )

		# Kind of filters
		self.FILTER_NONE = 0
		self.FILTER_EVERY_OTHER = 1
		self.FILTER_LAST_N_POINTS = 2

		self.plotPanelsParameters = plotPanelsParameters

		self.nplots = len(self.plotPanelsParameters)
		
		# Layout of the plots
		if self.nplots == 1:	
			self.rows=1
			self.cols=1
		elif self.nplots == 2:	
			self.rows=2
			self.cols=1
		elif self.nplots == 3:	
			self.rows=2
			self.cols=2
		elif self.nplots == 4:	
			self.rows=2
			self.cols=2
		else:	
			self.rows=2
			self.cols=3
		
		# The lock and clear variables are used to clear the plots without crashing the program.
		# The plots are updated by the appendRX method within a programmed period Tu. During the update, 
		# the clear method should not interfer in the plots to avoid the racing condition. That is why 
		# the lock variable was introduced. If the lock is held by appendRX method, other methods cannot
		# change the plots. After the update, the appendRX method releases the lock. So the clear method
		# activates the clear tag and starts a timer to try to clear the plots within a period T. If T < Tu,
		# the timer will clear the plots, unset the clear tag and stop. Otherwise, if Tu << T, the timer
		# will have a very small chance to clear the plots. That is why the clear tag is also verified by
		# appendRX method. In this case, the clearing is executed by who helds the lock first.
		self.lock  = True  # Locks the plots for updates
		self.clearTag = False # Asks to clear the plots

		# Creating panels
		bSizer = wx.BoxSizer( wx.VERTICAL )
		gSizer1 = wx.GridSizer( self.rows,self.cols,vgap=5,hgap=5 )
		bSizer.Add( gSizer1, 1, wx.EXPAND, 5 )
		bSizer1 = wx.BoxSizer( wx.VERTICAL )
		self.btnClearPanels = wx.Button( self, wx.ID_ANY, u"Limpar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer1.Add( self.btnClearPanels, 0, wx.ALL|wx.ALIGN_RIGHT, 5 )
		bSizer.Add( bSizer1, 0, wx.EXPAND, 5 )

		self.panels = []
		for p in self.plotPanelsParameters:
			plot = wxPlotPanel.wxPlotPanel(self, p["style"], p["fontsz"], p["dpi"])
			plot.setGrid()
			plot.setTitle(p["title"])
			plot.setXLabel(p["xlabel"])
			plot.setYLabel(p["ylabel"])
			panel = {"par":p,"plot":plot, "x":np.array([]), "y":np.array([])}
			self.panels.append(panel)
			gSizer1.Add(panel["plot"], proportion=1, flag=(wx.ALL|wx.EXPAND), border=2)

		self.lock = False # Unlocks the plots for update
		self.SetSizer( bSizer )
		self.Fit()
		self.Layout()
		# Connect Events
		self.btnClearPanels.Bind( wx.EVT_BUTTON, self.onBtnClearPanelsClick )
	
	@staticmethod
	def getStandardParameters():
		# Returns the standard parameters to initialize this class
		p = dict()
		p["title"]  = ""
		p["xlabel"] = ""
		p["ylabel"] = ""
		p["style"]  = "-"
		p["fontsz"] = 12
		p["dpi"]    = 75
		p["cmd"]    = 1
		p["xcol"]   = 1
		p["ycol"]   = 2
		p["xmul"]   = 1.0
		p["ymul"]   = 1.0
		p["filter"] = {"id":1,"maxpoints":1000}
		return [p]
	
	# Asks to clear the plots. 
	def onBtnClearPanelsClick(self, event):
		self.clear()
		event.Skip()

	def timerUpdate(self,event):
		# If the plots were cleared, stops the timer
		if not self.clearTag:
			self.timer.Stop()
		# Otherwise, if the lock is not held, held it, clear the plots
		# stop the timer and release the lock
		else:
			if not self.lock:
				self.lock = True
				self.clearPanels()
				self.timer.Stop()
				self.lock = False
		event.Skip()

	def clear(self):
		# If the clear tag is not set yet, set it and start the timer to
		# try to clear the plots periodically. The timer is stoped when 
		# the plots are cleared.
		if self.clearTag == False:
			self.clearTag = True
			self.timer = wx.Timer(self)
			self.Bind(wx.EVT_TIMER, self.timerUpdate, self.timer)
			self.timer.Start(milliseconds=250, oneShot=wx.TIMER_CONTINUOUS)

	def clearPanels(self):
		# Clears the panels
		for panel in self.panels:
			panel["x"] = np.array([])
			panel["y"] = np.array([])
			panel["plot"].draw(panel["x"],panel["y"])

	def appendRX(self, msgs):
		# If the lock is released, updates or clears the plots
		if not self.lock:

			# Helding the lock
			self.lock = True

			# If the clear tag is active, clears the plots
			if self.clearTag:
				self.clearPanels()
				self.clearTag = False

			# Otherwise, updates the plots
			else:
				for panel in self.panels:
					xmul = panel["par"]["xmul"]   # x multiplier
					ymul = panel["par"]["ymul"]   # y multiplier
					xcol = panel["par"]["xcol"]   # number of the column from which the x data is extracted
					ycol = panel["par"]["ycol"]   # number of the column from which the y data is extracted
					cmd  = panel["par"]["cmd"]    # number of the command from which the plot is generated
					filt = panel["par"]["filter"]["id"] # kind of filter
					maxp = panel["par"]["filter"]["maxpoints"] # maximum number of points of the filter
					plot = panel["plot"]         # plot panel
					x    = np.array([])          # temporary array to store the x data
					y    = np.array([])			 # temporary array to store the y data
					try:
						for msg in msgs:		
							msg = msg.split(",")
							rxcmd = int(msg[0])
							if rxcmd == cmd:
								x = np.append(x,xmul*float(msg[xcol]))
								y = np.append(y,ymul*float(msg[ycol]))
						if x.size > 0:
							panel["x"] = np.append(panel["x"],x)
							panel["y"] = np.append(panel["y"],y)
							
							# No filter
							xfiltered = panel["x"]
							yfiltered = panel["y"]

							# Filter every other point so that the array size is approximately maxp
							if filt == self.FILTER_EVERY_OTHER:
								if xfiltered.size > maxp:
									step = int(xfiltered.size / maxp)		
									xfiltered = panel["x"][::step]
									yfiltered = panel["y"][::step]

							# Filter the last maxp points
							elif filt == self.FILTER_LAST_N_POINTS:
								if xfiltered.size > maxp:
									xfiltered = panel["x"][-maxp:]
									yfiltered = panel["y"][-maxp:]

							plot.draw(xfiltered,yfiltered)
					except:
						pass
			self.lock = False

	def __del__( self ):
		pass
