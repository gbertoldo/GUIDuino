import GUIDuinoTemplate
import wx
import wx.adv
import copy
import serial
import wxpserial
from datetime import datetime
import os
import pickle
import PlotPanels
import wx.stc as stc
import sys

APP_VERSION_STRING="v.1.0.3"

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


def scale_bitmap(bitmap, width, height):
    image = bitmap.ConvertToImage()
    image = image.Scale(width, height, wx.IMAGE_QUALITY_HIGH)
    result = wx.Bitmap(image)
    return result

def onLinux() -> bool:
	if os.name == 'posix':
		return True
	return False

#
# Frame for configuration of the serial port
#
class SerialConfig(GUIDuinoTemplate.SerialConfig):
	def __init__(self, parent, serialParameters = None):
		GUIDuinoTemplate.SerialConfig.__init__(self, parent)

		# Adjusting window size for Linux
		if onLinux():
			width, height = self.GetSize()
			self.SetSize(width*1.2,height*1.2)

		self.parent = parent

		self.baudrateList = ["300","1200","2400","4800","9600","19200","37400","57600","74880","115200"]
		self.bytesizeList = ["7","8","9"]
		self.parityList   = ["None", "Even", "Odd"]
		self.stopbitsList = ["1","2"]
		self.rtsctsList   = ["Desabilitado","Habilitado"]

		self.choiceBaudrate.Clear()
		for item in self.baudrateList:
			self.choiceBaudrate.Append(item)

		self.choiceBytesize.Clear()
		for item in self.bytesizeList:
			self.choiceBytesize.Append(item)

		self.choiceParity.Clear()
		for item in self.parityList:
			self.choiceParity.Append(item)

		self.choiceStopbits.Clear()
		for item in self.stopbitsList:
			self.choiceStopbits.Append(item)

		self.choiceRTSCTS.Clear()
		for item in self.rtsctsList:
			self.choiceRTSCTS.Append(item)

		if serialParameters is not None:
			self.initSerialParameters = serialParameters
		else:
			self.initSerialParameters = self.getStandardParameters()

		self.fillForm(self.initSerialParameters)

	def fillForm(self, par):
		self.spinCtrlNotificationPeriod.SetValue(par["notificationPeriod"]) # ms
		self.choiceBaudrate.SetSelection(self.baudrateList.index(par["baudrate"]))
		self.choiceBytesize.SetSelection(self.bytesizeList.index(par["bytesize"]))
		self.choiceParity.SetSelection(self.parityList.index(par["parity"]))
		self.choiceStopbits.SetSelection(self.stopbitsList.index(par["stopbits"]))
		self.choiceRTSCTS.SetSelection(self.rtsctsList.index(par["rtscts"]))

	def extractForm(self):
		par = dict()
		par["notificationPeriod"] = self.spinCtrlNotificationPeriod.GetValue() # ms
		par["baudrate"] = self.baudrateList[self.choiceBaudrate.GetSelection()]
		par["bytesize"] = self.bytesizeList[self.choiceBytesize.GetSelection()]
		par["parity"]   = self.parityList[self.choiceParity.GetSelection()]
		par["stopbits"] = self.stopbitsList[self.choiceStopbits.GetSelection()]
		par["rtscts"]   = self.rtsctsList[self.choiceRTSCTS.GetSelection()]
		return par

	@staticmethod
	def getStandardParameters():
		par = dict()
		par["notificationPeriod"] = 250 # ms
		par["baudrate"] = "9600"
		par["bytesize"] = "8"
		par["parity"]   = "None"
		par["stopbits"] = "1"
		par["rtscts"]   = "Desabilitado"
		return par
	
	def getSerialParameters(self):
		return self.extractForm()

	def onBtnArduinoStandard( self, event ):
		self.fillForm( self.getStandardParameters() )
		event.Skip()

	def onBtnCancel( self, event ):
		self.Destroy()
		event.Skip()

	def onBtnApplyAndClose( self, event ):
		par = self.extractForm()
		self.parent.setSerialParameters(par)
		self.Destroy()


#
# Basic terminal to put the messages from the serial
#
class Terminal(GUIDuinoTemplate.Terminal):
	def __init__(self, parent, termParameters):
		GUIDuinoTemplate.Terminal.__init__(self, parent)

		self.parent = parent

		self.termParameters = termParameters

		self.txtTerminal = stc.StyledTextCtrl(self.panelTerm)
		bsizer = wx.BoxSizer(wx.VERTICAL)
		bsizer.Add(self.txtTerminal, proportion=1, flag=wx.EXPAND)
		self.panelTerm.SetSizer(bsizer)
		# Workaround to make the terminal read-only
		self.txtTerminal.Bind(wx.EVT_CHAR,self.onChar)

		self.fillForm(termParameters)
	
		self.eol = '\n'
		if os.name == 'posix':
			self.eol = '\n'

		now = datetime.now()
		self.outputFileName = now.strftime("log_%Y_%m_%d__%Hh_%Mmin_%Ss.csv")

	@staticmethod
	def getStandardParameters():
		par = dict()
		par["showSent"]   = True
		par["autoScroll"] = True
		par["onlyMsgs"]   = True
		par["save"]       = True
		return par

	def onChar(self):
		pass

	def getParameters(self):
		return self.termParameters

	def __appendTxt(self, txts, postamble):
		if postamble:
			for txt in txts:
				self.txtTerminal.AppendText(str(txt)+postamble)
		else:
			for txt in txts:
				self.txtTerminal.AppendText(str(txt))
		if self.checkBoxAutoscroll.IsChecked():
			self.txtTerminal.ScrollToEnd()

	def __saveToDisk(self, txts, postamble):
		if postamble:
			with open(self.outputFileName, 'a') as file:
					for txt in txts:
						file.write(str(txt)+postamble)
		else:
			with open(self.outputFileName, 'a') as file:
					for txt in txts:
						file.write(str(txt))

	def appendTX(self, data):
		self.__appendTxt(data,self.eol)

	def appendRX(self, data):
		if self.checkBoxOnlyMsgs.IsChecked():
			self.__appendTxt(data["msgs"],self.eol)

			if self.checkBoxSaveTerminal.IsChecked():
				self.__saveToDisk(data["msgs"],self.eol)
		else:		
			self.__appendTxt([data["raw"]],"")

			if self.checkBoxSaveTerminal.IsChecked():
				self.__saveToDisk(data["msgs"],"")

	def clear(self):
		self.txtTerminal.ClearAll()

	def extractForm(self):
		par = dict()
		par["showSent"]   = self.checkBoxTx.GetValue()
		par["autoScroll"] = self.checkBoxAutoscroll.GetValue()
		par["onlyMsgs"]   = self.checkBoxOnlyMsgs.GetValue()
		par["save"]       = self.checkBoxSaveTerminal.GetValue()
		return par
	
	def fillForm(self, par):
		self.checkBoxTx.SetValue(par["showSent"])
		self.checkBoxAutoscroll.SetValue(par["autoScroll"])
		self.checkBoxOnlyMsgs.SetValue(par["onlyMsgs"])
		self.checkBoxSaveTerminal.SetValue(par["save"])
	
	# Virtual event handlers, override them in your derived class
	def onCheckBoxTx( self, event ):
		par = self.extractForm()
		self.parent.saveTermParameters(par)
		event.Skip()

	def onCheckBoxAutoScroll( self, event ):
		par = self.extractForm()
		self.parent.saveTermParameters(par)
		event.Skip()

	def onCheckBoxOnlyMsgs( self, event ):
		par = self.extractForm()
		self.parent.saveTermParameters(par)
		event.Skip()

	def onCheckBoxSaveTerminal( self, event ):
		par = self.extractForm()
		self.parent.saveTermParameters(par)
		event.Skip()

	def onCheckBoxSaveTerminal( self, event ):
		par = self.extractForm()
		self.parent.saveTermParameters(par)
		now = datetime.now()
		self.outputFileName = now.strftime("log_%Y_%m_%d__%Hh_%Mmin_%Ss.csv")
		event.Skip()

	def onBtnClearTerminalClick( self, event ):
		self.clear()
		event.Skip()


#
# Workspace is a notebook where the data
# from the serial is presented as plots and text.
#
class Workspace(wx.Notebook):
	def __init__(self, parent, controller, plotPanelsParameters, terminalParameters):
		wx.Notebook.__init__(self, parent)

		self.parent = parent
		self.controller = controller

		self.panelPlot = PlotPanels.PlotPanels(self, plotPanelsParameters)
		self.panelTerm = Terminal(self,terminalParameters)

		self.AddPage(self.panelPlot, "Gráficos")
		self.AddPage(self.panelTerm, "Terminal")

	def clear(self):
		self.panelPlot.clear()
		self.panelTerm.clear()

	def saveTermParameters(self,par):
		self.controller.setTerminalParameters(par)

	def updateRX(self,data):
		self.panelPlot.appendRX(data["msgs"])
		self.panelTerm.appendRX(data)

	def updateTX(self,data):
		self.panelTerm.appendTX(data)


class MainFrame(GUIDuinoTemplate.MainFrame):
	def __init__(self, parent):
		GUIDuinoTemplate.MainFrame.__init__(self,parent)

		# 
		# Configuration parameters
		#
		self.configParameters = dict()
		
		self.loadConfigParameters()
	
		# Adjusting figures
		figReload = wx.Bitmap(resource_path("./fig/reload.png"))
		figReload = scale_bitmap(figReload, 15, 15)
		self.bmpBtnReload.SetBitmap(figReload)
		self.figConnected = wx.Bitmap(resource_path("./fig/connected.png"))
		self.figConnected = scale_bitmap(self.figConnected, 20, 20)
		self.figDisconnected = wx.Bitmap(resource_path("./fig/disconnected.png"))
		self.figDisconnected = scale_bitmap(self.figDisconnected, 20, 20)
		self.bmpConnStatus.SetBitmap(self.figDisconnected)

		# Serial connection
		self.wxpserial = None

		# Workspace
		self.workspace = None

		self.createControlPanel(self.configParameters["control"])
		self.createWorkspace(self.configParameters["plotpanels"],self.configParameters["terminal"])

		self.getAvailableSerialPorts()
		self.setDisconnectedAppearance()
		self.Maximize(True)

	def createWorkspace(self,plotPanelsParameters, terminalParameters):
		try:
			if self.workspace is not None:
				self.workspace.Destroy()
		except:
			pass

		self.workspaceSizer = wx.BoxSizer(wx.VERTICAL)
		self.workspace = Workspace(self.panelNotebook, self, plotPanelsParameters, terminalParameters)
		self.workspaceSizer.Add(self.workspace, wx.ID_ANY, wx.ALL|wx.EXPAND, 5)
		self.workspace.Layout()
		self.workspaceSizer.Fit(self.panelNotebook)
		self.panelNotebook.SetSizer(self.workspaceSizer)
		self.Layout()
		
	def loadConfigParameters(self):
		try:
			with open('config.cfg', 'rb') as f:
				self.configParameters = pickle.load(f)
		except:
			self.configParameters["serial"] = SerialConfig.getStandardParameters()
			self.configParameters["control"] = ControlConfig.getStandardParameters()
			self.configParameters["terminal"] = Terminal.getStandardParameters()
			self.configParameters["plotpanels"] = PlotPanels.PlotPanels.getStandardParameters()
			self.saveConfigParameters()

	def saveConfigParameters(self):
		with open('config.cfg', 'wb') as f:
			pickle.dump(self.configParameters,f)

	def setSerialParameters(self, par):
		self.configParameters["serial"] = par
		self.saveConfigParameters()

	def setControlParameters(self, par):
		self.configParameters["control"] = par
		self.saveConfigParameters()

	def setTerminalParameters(self, par):
		self.configParameters["terminal"] = par
		self.saveConfigParameters()

	def setPlotPanelsParameters(self, par):
		self.configParameters["plotpanels"] = par
		self.saveConfigParameters()

	def setConnectedAppearance(self):
		self.menubar.EnableTop(1,False)
		self.btnConnect.SetLabel("Desconectar")
		self.choiceSerial.Disable()
		self.bmpBtnReload.Disable()
		self.bmpConnStatus.SetBitmap(self.figConnected)
		self.controlPanelScrolledWindow.Enable()

	def setDisconnectedAppearance(self):
		self.menubar.EnableTop(1,True)
		self.btnConnect.SetLabel("Conectar")
		self.choiceSerial.Enable()
		self.bmpBtnReload.Enable()
		self.bmpConnStatus.SetBitmap(self.figDisconnected)
		self.controlPanelScrolledWindow.Disable()

	def wxPSerialUpdate(self, data):
		if len(data["errors"]) > 0:
			for error in data["errors"]:
				print(error)
			self.wxpserial.stop()
			self.wxpserial = None
			self.setDisconnectedAppearance()
			wx.MessageBox('Falha de conexão com a porta serial', 'Erro', wx.OK | wx.ICON_ERROR)
		self.workspace.updateRX(data)
	
	def getAvailableSerialPorts(self):
		# Getting the available ports
		commList = serial.tools.list_ports.comports()
		self.choiceSerial.Clear()
		for item in commList:
			self.choiceSerial.Append(item.device)
		if len(commList) > 0:
			self.choiceSerial.SetSelection(0)

	def onBmpBtnReloadClick( self, event ):
		self.getAvailableSerialPorts()

	def onBtnConnectClick( self, event ):

		if self.wxpserial is not None:
			self.wxpserial.stop()
			self.wxpserial = None
			self.setDisconnectedAppearance()
		else:
			idx = self.choiceSerial.GetSelection()
			if ( idx == wx.NOT_FOUND ):
				wx.MessageBox('Selecione um dispositivo', 'Alerta', wx.OK | wx.ICON_EXCLAMATION)
				return
			else:
				serialParameters = wxpserial.SerialParameters(self.choiceSerial.GetString(idx))

			serialParameters.parity = serial.PARITY_NONE
			if self.configParameters["serial"]["parity"] == "Even":
				serialParameters.parity = serial.PARITY_EVEN
			elif self.configParameters["serial"]["parity"] == "Odd":
				serialParameters.parity = serial.PARITY_ODD

			serialParameters.stopbits = serial.STOPBITS_ONE
			if self.configParameters["serial"]["stopbits"] == "2":
				serialParameters.stopbits = serial.STOPBITS_TWO

			serialParameters.baudrate = int(self.configParameters["serial"]["baudrate"])
			serialParameters.bytesize = int(self.configParameters["serial"]["bytesize"])

			try:
				self.wxpserial = wxpserial.wxPSerial(self
						, serialParameters=serialParameters
						, notificationPeriod=int(self.configParameters["serial"]["notificationPeriod"])
						)
				
				self.wxpserial.enableRawInput()

				self.wxpserial.start()

				self.workspace.clear()
				
				dlg = wxpserial.wxPSerialConnectionProgressDialog(self, u"Progresso de conexão", self.wxpserial)
				dlg.ShowModal()

				if self.wxpserial.isOpen():
					self.setConnectedAppearance()
				else:
					self.setDisconnectedAppearance()
					self.wxpserial = None
					wx.MessageBox('Erro ao conectar ao dispositivo.', 'Erro', wx.OK | wx.ICON_ERROR)

			except:
				wx.MessageBox('Erro ao conectar ao dispositivo. Verifique se a porta está ocupada.', 'Erro', wx.OK | wx.ICON_ERROR)

		event.Skip()

	# Executes the command of the button clicked
	def onControlButtonClick(self,event):
		if self.wxpserial is not None:
			for widget in self.widgetsList:
				if widget["id"] == event.GetEventObject().Id:
					msg=widget["par"]["cmd"]
					self.wxpserial.sendMessage(msg)
					self.workspace.updateTX([msg])
	
	# Executes the command of the button clicked including the field
	def onControlFieldButtonClick(self,event):
		for widget in self.widgetsList:
			if widget["id"] == event.GetEventObject().Id:
				msg=widget["par"]["preamble"]+widget["field"].GetValue()+widget["par"]["postamble"]
				self.wxpserial.sendMessage(msg)
				self.workspace.updateTX([msg])

	# Creates the control panel
	def createControlPanel(self, widgets):
		# If the scrolled window exists, destroy it and create another one
		try:
			self.controlPanelScrolledWindow.Destroy()
		except:
			pass

		# Creating the scrolled window
		bSizer = wx.BoxSizer( wx.VERTICAL )
		self.controlPanelScrolledWindow = wx.ScrolledWindow( self.panelBase, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.HSCROLL|wx.VSCROLL )
		self.controlPanelScrolledWindow.SetScrollRate( 5, 5 )
		bSizer.Add( self.controlPanelScrolledWindow, 1, wx.EXPAND, 5 )
		self.panelBase.SetSizer( bSizer )
		self.panelBase.Layout()
		bSizer.Fit( self.panelBase )

		# Creating the sizer to add the buttons and fields
		controlPanelSizer = wx.BoxSizer( wx.VERTICAL )

		# Adding the buttons to the panel
		controlButtonsSizer = wx.GridSizer( 0, 2, 0, 0 )

		self.widgetsList = []

		for item in widgets["buttons"]:
			btn = wx.Button( self.controlPanelScrolledWindow, wx.ID_ANY, item["name"], wx.DefaultPosition, wx.DefaultSize, 0 )
			controlButtonsSizer.Add( btn, 0, wx.ALL|wx.EXPAND, 5 )
			btn.Bind( wx.EVT_BUTTON, self.onControlButtonClick )
			item["button"]=btn.Id
			self.widgetsList.append({"id":btn.Id,"button":btn, "par":item})

		controlPanelSizer.Add( controlButtonsSizer, 0, wx.EXPAND, 5 )

		# Adding the fields to the panel
		for item in widgets["fields"]:
			bSizer16 = wx.BoxSizer( wx.HORIZONTAL )

			field = wx.TextCtrl( self.controlPanelScrolledWindow, wx.ID_ANY, item["value"], wx.DefaultPosition, wx.DefaultSize, wx.TE_RIGHT )
			bSizer16.Add( field, 1, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

			btn = wx.Button( self.controlPanelScrolledWindow, wx.ID_ANY, item["name"], wx.DefaultPosition, wx.DefaultSize, 0 )
			bSizer16.Add( btn, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

			btn.Bind( wx.EVT_BUTTON, self.onControlFieldButtonClick )

			item["button"]=btn.Id
			item["field"]=field.Id
			self.widgetsList.append({"id":btn.Id,"button":btn,"field":field, "par":item})

			controlPanelSizer.Add( bSizer16, 0, wx.EXPAND, 5 )


		self.controlPanelScrolledWindow.SetSizer( controlPanelSizer )
		self.controlPanelScrolledWindow.Layout()
		controlPanelSizer.Fit( self.controlPanelScrolledWindow )
		self.setDisconnectedAppearance()

	def onMenuItemCloseSelection( self, event ):
		self.Destroy()
		event.Skip()

	def onMenuItemConnectionSelection( self, event ):
		frm = SerialConfig(self, self.configParameters["serial"])
		frm.Show()
		event.Skip()

	def onMenuItemControlSelection( self, event ):
		frm = ControlConfig(self,self.configParameters["control"])
		frm.Show()
		event.Skip()

	def onMenuItemPlotSelection( self, event ):
		frm = PlotPanelsConfig(self,self.configParameters["plotpanels"])
		frm.Show()
		event.Skip()

	def onMenuItemAboutSelection( self, event ):
		aboutInfo = wx.adv.AboutDialogInfo()
		aboutInfo.SetName("GUIDuino")
		aboutInfo.SetIcon(wx.Icon(resource_path("./fig/guiduino-icon.png"), desiredWidth=10))
		aboutInfo.SetVersion(APP_VERSION_STRING)
		aboutInfo.SetDescription("Graphical User Interface (GUI) para Arduino")
		aboutInfo.SetCopyright("(C) 2023 - Universidade Tecnológica Federal do Paraná")
		#aboutInfo.SetWebSite("http:#myapp.org")
		aboutInfo.AddDeveloper("Guilherme Bertoldo")
		aboutInfo.AddArtist("Guilherme Bertoldo")
		aboutInfo.AddArtist("uxwing.com")

		wx.adv.AboutBox(aboutInfo)
		event.Skip()


class ControlConfig(GUIDuinoTemplate.ControlConfig):
	def __init__(self, parent, controlWidgets):
		GUIDuinoTemplate.ControlConfig.__init__(self,parent)

		# Getting a reference of the parent window
		self.parent = parent

		# Setting the title of each column
		self.gridButtons.SetColLabelValue(0,"Título")
		self.gridButtons.SetColLabelValue(1,"Comando")
		self.gridFields.SetColLabelValue(0,"Título")
		self.gridFields.SetColLabelValue(1,"Preâmbulo")
		self.gridFields.SetColLabelValue(2,"Valor padrão")
		self.gridFields.SetColLabelValue(3,"Postâmbulo")

		# Creating a backup of the parent configuration
		self.controlConfigBKP = copy.copy(controlWidgets)

		# Initializing the buttons grid
		self.gridButtons.AppendRows(len(controlWidgets["buttons"]))
		self.spinButtons.SetValue(len(controlWidgets["buttons"]))
		row=0
		for btn in controlWidgets["buttons"]:
			self.gridButtons.SetCellValue(row, 0, btn["name"])
			self.gridButtons.SetCellValue(row, 1, btn["cmd"])
			row=row+1

		# Initializing the fields grid
		self.gridFields.AppendRows(len(controlWidgets["fields"]))
		self.spinFields.SetValue(len(controlWidgets["fields"]))
		row=0
		for field in controlWidgets["fields"]:
			self.gridFields.SetCellValue(row, 0, field["name"])
			self.gridFields.SetCellValue(row, 1, field["preamble"])
			self.gridFields.SetCellValue(row, 2, field["value"])
			self.gridFields.SetCellValue(row, 3, field["postamble"])
			row=row+1

		self.Layout()

	@staticmethod
	def getStandardParameters():
		par = dict()
		par["buttons"] = []
		par["fields"] = []
		return par

	# Updates the number of buttons
	def onSpinButtonsCtrl( self, event ):
		self.updateGrid(self.gridButtons,self.spinButtons)
		event.Skip()

	# Updates the number of fields
	def onSpinFieldsCtrl( self, event ):
		self.updateGrid(self.gridFields,self.spinFields)
		event.Skip()

	# Updates the number of rows of a grid according to the spin value
	def updateGrid(self, grid, spin):
		sz = spin.GetValue()
		sz = sz - grid.GetNumberRows()
		if sz > 0:
			grid.AppendRows(sz)
			self.Layout()
		elif sz < 0:
			grid.DeleteRows(grid.GetNumberRows()+sz,-sz)
			self.Layout()
		
	# On cancel, resets the control panel to its initial value (backup)
	def onBtnCancelClick( self, event ):
		self.parent.setControlParameters(self.controlConfigBKP)
		self.parent.createControlPanel(self.controlConfigBKP)
		self.parent.Layout()
		self.Destroy()
		event.Skip()

	# Applies the changes to the control panel
	def onBtnApplyClick( self, event ):
		buttons=[]
		fields=[]
		par = self.getStandardParameters()
		for row in range(0,self.gridButtons.GetNumberRows()):
			buttons.append({"name":self.gridButtons.GetCellValue(row,0),"cmd":self.gridButtons.GetCellValue(row,1),"button":None})
		par["buttons"]=buttons
		for row in range(0,self.gridFields.GetNumberRows()):
			fields.append({"name":self.gridFields.GetCellValue(row,0),"preamble":self.gridFields.GetCellValue(row,1),"value":self.gridFields.GetCellValue(row,2),"postamble":self.gridFields.GetCellValue(row,3),"field":None,"button":None})
		par["fields"]=fields
		self.parent.setControlParameters(par)
		self.parent.createControlPanel(par)
		self.parent.Layout()
		event.Skip()

	# Applies the changes and exits
	def onBtnOkClick( self, event ):
		self.onBtnApplyClick(event)
		self.Destroy()
		event.Skip()

class PlotPanelsConfig(GUIDuinoTemplate.PlotPanelsConfig):
	def __init__(self, parent, plotPanelsParameters):
		GUIDuinoTemplate.PlotPanelsConfig.__init__(self,parent)
		self.parent = parent
		self.plotPanelsParameters = plotPanelsParameters
		self.plotList = plotPanelsParameters
		self.updateListBox()

	def replaceItem(self, oldItem, newItem):
		idx = self.plotList.index(oldItem)
		if idx >=0:
			self.plotList[idx] = newItem 
			self.updateListBox()

	def updateListBox(self):
		self.listBoxPlots.Clear()
		i = 0
		for item in self.plotList:
			i=i+1
			self.listBoxPlots.Append("Plot "+str(i)+": (X:"+str(item["xcol"])+",Y:"+str(item["ycol"])+") "+item["title"])

	def onListBoxDClick( self, event ):
		self.onBtnEditClick(event)

	def onBtnAddClick( self, event ):
		if len(self.plotList) < 6:
			par = PlotConfig.getStandardParameters()
			self.plotList.append(par)
			self.updateListBox()
			frm = PlotConfig(self, par)
			frm.Show()
			if len(self.plotList) == 6:
				self.btnAdd.Disable()
		event.Skip()

	def onBtnEditClick( self, event ):
		idx = self.listBoxPlots.GetSelection()
		if idx != wx.NOT_FOUND:
			frm = PlotConfig(self, self.plotList[idx])
			frm.Show()
		event.Skip()

	def onBtnMoveUpClick( self, event ):
		idx = self.listBoxPlots.GetSelection()
		if idx != wx.NOT_FOUND:
			if idx > 0:
				p = self.plotList[idx]
				self.plotList.remove(p)
				self.plotList.insert(idx-1,p)
				self.updateListBox()
				self.listBoxPlots.SetSelection(idx-1)
		event.Skip()

	def onBtnMoveDownClick( self, event ):
		idx = self.listBoxPlots.GetSelection()
		if idx != wx.NOT_FOUND:
			if idx+1 <= len(self.plotList):
				p = self.plotList[idx]
				self.plotList.remove(p)
				self.plotList.insert(idx+1,p)
				self.updateListBox()
				self.listBoxPlots.SetSelection(idx+1)
		event.Skip()

	def onBtnDeleteClick( self, event ):
		idx = self.listBoxPlots.GetSelection()
		if idx != wx.NOT_FOUND:
			self.plotList.remove(self.plotList[idx])
			self.updateListBox()
			if len(self.plotList) < 6:
				self.btnAdd.Enable()
		event.Skip()

	def onBtnCancelClick( self, event ):
		self.parent.createWorkspace(self.parent.configParameters["plotpanels"],self.parent.configParameters["terminal"])
		self.Destroy()
		event.Skip()

	def onBtnApplyClick( self, event ):
		self.parent.createWorkspace(self.plotList,self.parent.configParameters["terminal"])
		event.Skip()

	def onBtnApplyAndCloseClick( self, event ):
		self.plotPanelsParameters = self.plotList
		self.parent.createWorkspace(self.plotList,self.parent.configParameters["terminal"])
		self.parent.setPlotPanelsParameters(self.plotPanelsParameters)
		self.Destroy()
		event.Skip()

class PlotConfig(GUIDuinoTemplate.PlotConfig):
	def __init__(self, parent, plotParameters):
		GUIDuinoTemplate.PlotConfig.__init__(self, parent)

		# Adjusting window size for Linux
		if onLinux():
			width, height = self.GetSize()
			self.SetSize(width*1.2,height*1.3)

		self.parent = parent
		self.plotParameters = plotParameters
		self.choiceStyleChoices     = [ u"Linha", u"Pontos", u"Tracejado", u"Linha e pontos" ]
		self.choiceStyleChoicesSymb = [ "-", ".", "--", ".-"] 

		self.fillForm(self.plotParameters)
	
	@staticmethod
	def getStandardParameters():
		return PlotPanels.PlotPanels.getStandardParameters()[0]

	def fillForm(self, p):
		self.txtTitle.SetValue(p["title"])
		self.txtXTitle.SetValue(p["xlabel"])
		self.txtYTitle.SetValue(p["ylabel"])
		self.spinCMD.SetValue(p["cmd"])
		self.spinXCol.SetValue(p["xcol"])
		self.spinYCol.SetValue(p["ycol"])
		self.txtXMul.SetValue(str(p["xmul"]))
		self.txtYMul.SetValue(str(p["ymul"]))
		self.choiceFilter.SetSelection(p["filter"]["id"])
		self.spinMaxPoints.SetValue(p["filter"]["maxpoints"])
		self.choiceStyle.SetSelection(self.choiceStyleChoicesSymb.index(p["style"]))
		self.spinFontSize.SetValue(p["fontsz"])
		self.spinDPI.SetValue(p["dpi"])		
		if self.choiceFilter.GetSelection() == 0:
			self.spinMaxPoints.Disable()
		else:
			self.spinMaxPoints.Enable()
		pass

	def extractForm(self):
		error = False
		p = self.getStandardParameters()
		p["title"] = self.txtTitle.GetValue()
		p["xlabel"] = self.txtXTitle.GetValue()
		p["ylabel"] = self.txtYTitle.GetValue()
		p["cmd"] = self.spinCMD.GetValue()
		p["xcol"] = self.spinXCol.GetValue()
		p["ycol"] = self.spinYCol.GetValue()
		tmp = self.strtonum(self.txtXMul)
		p["xmul"] = tmp["result"]
		error = error or tmp["error"] 
		tmp = self.strtonum(self.txtYMul)
		p["ymul"] = tmp["result"]
		error = error or tmp["error"] 
		p["filter"]["id"] = self.choiceFilter.GetSelection()
		p["filter"]["maxpoints"] = self.spinMaxPoints.GetValue()
		p["style"] = self.choiceStyleChoicesSymb[self.choiceStyle.GetSelection()]
		p["fontsz"] = self.spinFontSize.GetValue()
		p["dpi"] = self.spinDPI.GetValue()		
		return {"result":p, "error":error}
	
	def strtonum(self, txtCtrl):
		num = 0
		error = False
		try:
			num = float(txtCtrl.GetValue())
		except:
			wx.MessageBox("Valor inválido: "+txtCtrl.GetValue(), 'Error', wx.OK | wx.ICON_ERROR)
			txtCtrl.SetFocus()
			error = True
		return {"result":num, "error": error}
	
	def onChoiceFilter( self, event ):
		if self.choiceFilter.GetSelection() == 0:
			self.spinMaxPoints.Disable()
		else:
			self.spinMaxPoints.Enable()
		event.Skip()

	def onBtnCancelClick( self, event ):
		self.Destroy()
		event.Skip()

	def onBtnApplyClick( self, event ):
		tmp = self.extractForm()
		if tmp["error"]:
			event.Skip()
			return
		else:
			p = tmp["result"]
			self.parent.replaceItem(self.plotParameters,p)
			event.Skip()
			self.Destroy()
			return
