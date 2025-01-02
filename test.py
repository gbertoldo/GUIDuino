import wx

class Terminal ( wx.Panel ):

	def __init__( self, parent, id = wx.ID_ANY, pos = wx.DefaultPosition, size = wx.Size( -1,-1 ), style = wx.TAB_TRAVERSAL, name = wx.EmptyString ):
		wx.Panel.__init__ ( self, parent, id = id, pos = pos, size = size, style = style, name = name )

		self.SetMinSize( wx.Size( 500,300 ) )

		bSizer8 = wx.BoxSizer( wx.VERTICAL )

		self.m_panel3 = wx.Panel( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TAB_TRAVERSAL )
		bSizer9 = wx.BoxSizer( wx.VERTICAL )

		self.txtTerminal = wx.TextCtrl( self.m_panel3, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.HSCROLL|wx.TE_MULTILINE|wx.TE_READONLY )
		bSizer9.Add( self.txtTerminal, 1, wx.ALL|wx.EXPAND, 5 )

		bSizer17 = wx.BoxSizer( wx.HORIZONTAL )

		self.checkBoxSaveTerminal = wx.CheckBox( self.m_panel3, wx.ID_ANY, u"Salvar em arquivo", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer17.Add( self.checkBoxSaveTerminal, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.btnClearTerminal = wx.Button( self.m_panel3, wx.ID_ANY, u"Limpar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer17.Add( self.btnClearTerminal, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )


		bSizer9.Add( bSizer17, 0, 0, 5 )


		self.m_panel3.SetSizer( bSizer9 )
		self.m_panel3.Layout()
		bSizer9.Fit( self.m_panel3 )
		bSizer8.Add( self.m_panel3, 1, wx.EXPAND, 5 )


		self.SetSizer( bSizer8 )
		self.Layout()
		bSizer8.Fit( self )

		# Connect Events
		self.checkBoxSaveTerminal.Bind( wx.EVT_CHECKBOX, self.onCheckBoxSaveTerminal )
		self.btnClearTerminal.Bind( wx.EVT_BUTTON, self.onBtnClearTerminalClick )

	def __del__( self ):
		pass


	# Virtual event handlers, override them in your derived class
	def onCheckBoxSaveTerminal( self, event ):
		event.Skip()

	def onBtnClearTerminalClick( self, event ):
		event.Skip()


class Workspace(wx.Notebook):
  def __init__(self, parent):
    wx.Notebook.__init__(self, parent)

    panel1 = wx.Panel(self)
    #panel1.SetBackgroundColour(wx.BLACK)
    panel2 = Terminal(self)
    #panel2.SetBackgroundColour(wx.BLUE)

    self.AddPage(panel1, "Gráficos")
    self.AddPage(panel2, "Terminal")


class Test(wx.Frame):
  def __init__(self, parent):
    wx.Frame.__init__(self,parent, pos = wx.DefaultPosition, size = wx.Size( 850,500 ), style = wx.DEFAULT_FRAME_STYLE|wx.TAB_TRAVERSAL)

    # creates the main panel
    panel = wx.Panel(self)
    #panel.SetBackgroundColour(wx.RED)

    # Creating a sizer
    vbox = wx.BoxSizer(wx.VERTICAL)

    ws = Workspace(panel)

    vbox.Add(ws, wx.ID_ANY, wx.EXPAND | wx.ALL, 5)
    
    # Adds the midPan to the sizer
    panel.SetSizer(vbox)





app = wx.App()

frm = Test(None)
frm.Show()

app.MainLoop()