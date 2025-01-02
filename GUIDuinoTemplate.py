# -*- coding: utf-8 -*-

###########################################################################
## Python code generated with wxFormBuilder (version 3.10.1-0-g8feb16b)
## http://www.wxformbuilder.org/
##
## PLEASE DO *NOT* EDIT THIS FILE!
###########################################################################

import wx
import wx.xrc
import wx.grid

###########################################################################
## Class MainFrame
###########################################################################

class MainFrame ( wx.Frame ):

	def __init__( self, parent ):
		wx.Frame.__init__ ( self, parent, id = wx.ID_ANY, title = u"GUIDuino", pos = wx.DefaultPosition, size = wx.Size( 850,500 ), style = wx.DEFAULT_FRAME_STYLE|wx.TAB_TRAVERSAL )

		self.SetSizeHints( wx.DefaultSize, wx.DefaultSize )

		bSizer1 = wx.BoxSizer( wx.VERTICAL )

		self.m_panel1 = wx.Panel( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TAB_TRAVERSAL )
		fgSizer1 = wx.FlexGridSizer( 0, 2, 0, 0 )
		fgSizer1.AddGrowableCol( 1 )
		fgSizer1.AddGrowableRow( 0 )
		fgSizer1.SetFlexibleDirection( wx.BOTH )
		fgSizer1.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

		bSizer3 = wx.BoxSizer( wx.VERTICAL )

		sbSizer1 = wx.StaticBoxSizer( wx.StaticBox( self.m_panel1, wx.ID_ANY, u"Conexão" ), wx.VERTICAL )

		sbSizer1.SetMinSize( wx.Size( 250,-1 ) )
		bSizer5 = wx.BoxSizer( wx.HORIZONTAL )

		self.bmpConnStatus = wx.StaticBitmap( sbSizer1.GetStaticBox(), wx.ID_ANY, wx.NullBitmap, wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer5.Add( self.bmpConnStatus, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		choiceSerialChoices = []
		self.choiceSerial = wx.Choice( sbSizer1.GetStaticBox(), wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, choiceSerialChoices, 0 )
		self.choiceSerial.SetSelection( 0 )
		bSizer5.Add( self.choiceSerial, 1, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.bmpBtnReload = wx.BitmapButton( sbSizer1.GetStaticBox(), wx.ID_ANY, wx.NullBitmap, wx.DefaultPosition, wx.DefaultSize, wx.BU_AUTODRAW|0 )
		bSizer5.Add( self.bmpBtnReload, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )


		sbSizer1.Add( bSizer5, 0, wx.EXPAND, 5 )

		bSizer6 = wx.BoxSizer( wx.HORIZONTAL )


		sbSizer1.Add( bSizer6, 0, wx.EXPAND, 5 )

		self.btnConnect = wx.Button( sbSizer1.GetStaticBox(), wx.ID_ANY, u"Conectar", wx.DefaultPosition, wx.DefaultSize, 0 )
		sbSizer1.Add( self.btnConnect, 0, wx.ALL|wx.EXPAND, 5 )


		bSizer3.Add( sbSizer1, 0, wx.EXPAND|wx.TOP|wx.BOTTOM|wx.LEFT, 5 )

		sbSizer2 = wx.StaticBoxSizer( wx.StaticBox( self.m_panel1, wx.ID_ANY, u"Controle" ), wx.VERTICAL )

		self.panelBase = wx.Panel( sbSizer2.GetStaticBox(), wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TAB_TRAVERSAL )
		sbSizer2.Add( self.panelBase, 1, wx.EXPAND, 5 )


		bSizer3.Add( sbSizer2, 1, wx.EXPAND|wx.TOP|wx.BOTTOM|wx.LEFT, 5 )


		fgSizer1.Add( bSizer3, 1, wx.EXPAND, 5 )

		bSizer4 = wx.BoxSizer( wx.VERTICAL )

		self.panelNotebook = wx.Panel( self.m_panel1, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TAB_TRAVERSAL )
		self.panelNotebook.SetMinSize( wx.Size( 300,400 ) )

		bSizer4.Add( self.panelNotebook, 1, wx.EXPAND, 5 )


		fgSizer1.Add( bSizer4, 1, wx.EXPAND|wx.TOP|wx.BOTTOM|wx.RIGHT, 5 )


		self.m_panel1.SetSizer( fgSizer1 )
		self.m_panel1.Layout()
		fgSizer1.Fit( self.m_panel1 )
		bSizer1.Add( self.m_panel1, 1, wx.EXPAND, 5 )


		self.SetSizer( bSizer1 )
		self.Layout()
		self.menubar = wx.MenuBar( 0 )
		self.menuFile = wx.Menu()
		self.menuItemClose = wx.MenuItem( self.menuFile, wx.ID_ANY, u"Fechar", wx.EmptyString, wx.ITEM_NORMAL )
		self.menuFile.Append( self.menuItemClose )

		self.menubar.Append( self.menuFile, u"Arquivo" )

		self.menuSetup = wx.Menu()
		self.menuItemConnection = wx.MenuItem( self.menuSetup, wx.ID_ANY, u"Conexão", wx.EmptyString, wx.ITEM_NORMAL )
		self.menuSetup.Append( self.menuItemConnection )

		self.menuItemControl = wx.MenuItem( self.menuSetup, wx.ID_ANY, u"Controle", wx.EmptyString, wx.ITEM_NORMAL )
		self.menuSetup.Append( self.menuItemControl )

		self.menuItemPlot = wx.MenuItem( self.menuSetup, wx.ID_ANY, u"Gráfico", wx.EmptyString, wx.ITEM_NORMAL )
		self.menuSetup.Append( self.menuItemPlot )

		self.menubar.Append( self.menuSetup, u"Configurar" )

		self.menuHelp = wx.Menu()
		self.menuItemAbout = wx.MenuItem( self.menuHelp, wx.ID_ANY, u"Sobre", wx.EmptyString, wx.ITEM_NORMAL )
		self.menuHelp.Append( self.menuItemAbout )

		self.menubar.Append( self.menuHelp, u"Ajuda" )

		self.SetMenuBar( self.menubar )


		self.Centre( wx.BOTH )

		# Connect Events
		self.bmpBtnReload.Bind( wx.EVT_BUTTON, self.onBmpBtnReloadClick )
		self.btnConnect.Bind( wx.EVT_BUTTON, self.onBtnConnectClick )
		self.Bind( wx.EVT_MENU, self.onMenuItemCloseSelection, id = self.menuItemClose.GetId() )
		self.Bind( wx.EVT_MENU, self.onMenuItemConnectionSelection, id = self.menuItemConnection.GetId() )
		self.Bind( wx.EVT_MENU, self.onMenuItemControlSelection, id = self.menuItemControl.GetId() )
		self.Bind( wx.EVT_MENU, self.onMenuItemPlotSelection, id = self.menuItemPlot.GetId() )
		self.Bind( wx.EVT_MENU, self.onMenuItemAboutSelection, id = self.menuItemAbout.GetId() )

	def __del__( self ):
		pass


	# Virtual event handlers, override them in your derived class
	def onBmpBtnReloadClick( self, event ):
		event.Skip()

	def onBtnConnectClick( self, event ):
		event.Skip()

	def onMenuItemCloseSelection( self, event ):
		event.Skip()

	def onMenuItemConnectionSelection( self, event ):
		event.Skip()

	def onMenuItemControlSelection( self, event ):
		event.Skip()

	def onMenuItemPlotSelection( self, event ):
		event.Skip()

	def onMenuItemAboutSelection( self, event ):
		event.Skip()


###########################################################################
## Class Terminal
###########################################################################

class Terminal ( wx.Panel ):

	def __init__( self, parent, id = wx.ID_ANY, pos = wx.DefaultPosition, size = wx.Size( 600,300 ), style = wx.TAB_TRAVERSAL, name = wx.EmptyString ):
		wx.Panel.__init__ ( self, parent, id = id, pos = pos, size = size, style = style, name = name )

		self.SetMinSize( wx.Size( 500,300 ) )

		bSizer8 = wx.BoxSizer( wx.VERTICAL )

		self.m_panel3 = wx.Panel( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TAB_TRAVERSAL )
		bSizer171 = wx.BoxSizer( wx.VERTICAL )

		self.panelTerm = wx.Panel( self.m_panel3, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TAB_TRAVERSAL )
		bSizer171.Add( self.panelTerm, 1, wx.EXPAND, 5 )

		bSizer17 = wx.BoxSizer( wx.HORIZONTAL )

		self.checkBoxTx = wx.CheckBox( self.m_panel3, wx.ID_ANY, u"Enviados", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.checkBoxTx.SetValue(True)
		bSizer17.Add( self.checkBoxTx, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.checkBoxAutoscroll = wx.CheckBox( self.m_panel3, wx.ID_ANY, u"Auto-rolagem", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.checkBoxAutoscroll.SetValue(True)
		bSizer17.Add( self.checkBoxAutoscroll, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.checkBoxOnlyMsgs = wx.CheckBox( self.m_panel3, wx.ID_ANY, u"Apenas mensagens", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.checkBoxOnlyMsgs.SetValue(True)
		bSizer17.Add( self.checkBoxOnlyMsgs, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.checkBoxSaveTerminal = wx.CheckBox( self.m_panel3, wx.ID_ANY, u"Salvar", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.checkBoxSaveTerminal.SetValue(True)
		bSizer17.Add( self.checkBoxSaveTerminal, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.btnClearTerminal = wx.Button( self.m_panel3, wx.ID_ANY, u"Limpar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer17.Add( self.btnClearTerminal, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )


		bSizer171.Add( bSizer17, 0, wx.ALIGN_RIGHT, 5 )


		self.m_panel3.SetSizer( bSizer171 )
		self.m_panel3.Layout()
		bSizer171.Fit( self.m_panel3 )
		bSizer8.Add( self.m_panel3, 1, wx.EXPAND, 5 )


		self.SetSizer( bSizer8 )
		self.Layout()

		# Connect Events
		self.checkBoxTx.Bind( wx.EVT_CHECKBOX, self.onCheckBoxTx )
		self.checkBoxAutoscroll.Bind( wx.EVT_CHECKBOX, self.onCheckBoxAutoScroll )
		self.checkBoxOnlyMsgs.Bind( wx.EVT_CHECKBOX, self.onCheckBoxOnlyMsgs )
		self.checkBoxSaveTerminal.Bind( wx.EVT_CHECKBOX, self.onCheckBoxSaveTerminal )
		self.btnClearTerminal.Bind( wx.EVT_BUTTON, self.onBtnClearTerminalClick )

	def __del__( self ):
		pass


	# Virtual event handlers, override them in your derived class
	def onCheckBoxTx( self, event ):
		event.Skip()

	def onCheckBoxAutoScroll( self, event ):
		event.Skip()

	def onCheckBoxOnlyMsgs( self, event ):
		event.Skip()

	def onCheckBoxSaveTerminal( self, event ):
		event.Skip()

	def onBtnClearTerminalClick( self, event ):
		event.Skip()


###########################################################################
## Class ControlConfig
###########################################################################

class ControlConfig ( wx.Frame ):

	def __init__( self, parent ):
		wx.Frame.__init__ ( self, parent, id = wx.ID_ANY, title = u"Configuração do controle", pos = wx.DefaultPosition, size = wx.Size( 800,400 ), style = wx.DEFAULT_FRAME_STYLE|wx.TAB_TRAVERSAL )

		self.SetSizeHints( wx.DefaultSize, wx.DefaultSize )

		bSizer10 = wx.BoxSizer( wx.VERTICAL )

		self.m_panel4 = wx.Panel( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TAB_TRAVERSAL )
		bSizer11 = wx.BoxSizer( wx.VERTICAL )

		fgSizer2 = wx.FlexGridSizer( 0, 2, 0, 0 )
		fgSizer2.AddGrowableCol( 0 )
		fgSizer2.AddGrowableCol( 1 )
		fgSizer2.AddGrowableRow( 0 )
		fgSizer2.SetFlexibleDirection( wx.BOTH )
		fgSizer2.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

		sbSizer3 = wx.StaticBoxSizer( wx.StaticBox( self.m_panel4, wx.ID_ANY, u"Botões" ), wx.VERTICAL )

		bSizer12 = wx.BoxSizer( wx.HORIZONTAL )

		self.m_staticText2 = wx.StaticText( sbSizer3.GetStaticBox(), wx.ID_ANY, u"Número de botões", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText2.Wrap( -1 )

		bSizer12.Add( self.m_staticText2, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.spinButtons = wx.SpinCtrl( sbSizer3.GetStaticBox(), wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.SP_ARROW_KEYS, 0, 20, 0 )
		bSizer12.Add( self.spinButtons, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )


		sbSizer3.Add( bSizer12, 0, wx.EXPAND, 5 )

		self.gridButtons = wx.grid.Grid( sbSizer3.GetStaticBox(), wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, 0 )

		# Grid
		self.gridButtons.CreateGrid( 0, 2 )
		self.gridButtons.EnableEditing( True )
		self.gridButtons.EnableGridLines( True )
		self.gridButtons.EnableDragGridSize( False )
		self.gridButtons.SetMargins( 0, 0 )

		# Columns
		self.gridButtons.EnableDragColMove( False )
		self.gridButtons.EnableDragColSize( True )
		self.gridButtons.SetColLabelSize( wx.grid.GRID_AUTOSIZE )
		self.gridButtons.SetColLabelAlignment( wx.ALIGN_CENTER, wx.ALIGN_CENTER )

		# Rows
		self.gridButtons.EnableDragRowSize( True )
		self.gridButtons.SetRowLabelAlignment( wx.ALIGN_CENTER, wx.ALIGN_CENTER )

		# Label Appearance

		# Cell Defaults
		self.gridButtons.SetDefaultCellAlignment( wx.ALIGN_LEFT, wx.ALIGN_TOP )
		sbSizer3.Add( self.gridButtons, 0, wx.ALL|wx.EXPAND, 5 )


		fgSizer2.Add( sbSizer3, 1, wx.ALL|wx.EXPAND, 5 )

		sbSizer4 = wx.StaticBoxSizer( wx.StaticBox( self.m_panel4, wx.ID_ANY, u"Campos" ), wx.VERTICAL )

		bSizer16 = wx.BoxSizer( wx.HORIZONTAL )

		self.m_staticText3 = wx.StaticText( sbSizer4.GetStaticBox(), wx.ID_ANY, u"Número de campos", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText3.Wrap( -1 )

		bSizer16.Add( self.m_staticText3, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.spinFields = wx.SpinCtrl( sbSizer4.GetStaticBox(), wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.SP_ARROW_KEYS, 0, 20, 0 )
		bSizer16.Add( self.spinFields, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )


		sbSizer4.Add( bSizer16, 0, wx.EXPAND, 5 )

		self.gridFields = wx.grid.Grid( sbSizer4.GetStaticBox(), wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, 0 )

		# Grid
		self.gridFields.CreateGrid( 0, 4 )
		self.gridFields.EnableEditing( True )
		self.gridFields.EnableGridLines( True )
		self.gridFields.EnableDragGridSize( False )
		self.gridFields.SetMargins( 0, 0 )

		# Columns
		self.gridFields.EnableDragColMove( False )
		self.gridFields.EnableDragColSize( True )
		self.gridFields.SetColLabelSize( wx.grid.GRID_AUTOSIZE )
		self.gridFields.SetColLabelAlignment( wx.ALIGN_CENTER, wx.ALIGN_CENTER )

		# Rows
		self.gridFields.EnableDragRowSize( True )
		self.gridFields.SetRowLabelAlignment( wx.ALIGN_CENTER, wx.ALIGN_CENTER )

		# Label Appearance

		# Cell Defaults
		self.gridFields.SetDefaultCellAlignment( wx.ALIGN_LEFT, wx.ALIGN_TOP )
		sbSizer4.Add( self.gridFields, 0, wx.ALL|wx.EXPAND, 5 )


		fgSizer2.Add( sbSizer4, 0, wx.ALL|wx.EXPAND, 5 )


		bSizer11.Add( fgSizer2, 1, wx.EXPAND, 5 )

		self.m_staticline4 = wx.StaticLine( self.m_panel4, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.LI_HORIZONTAL )
		bSizer11.Add( self.m_staticline4, 0, wx.EXPAND |wx.ALL, 5 )

		bSizer17 = wx.BoxSizer( wx.HORIZONTAL )

		self.btnCancel = wx.Button( self.m_panel4, wx.ID_ANY, u"Cancelar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer17.Add( self.btnCancel, 0, wx.ALL, 5 )

		self.btnApply = wx.Button( self.m_panel4, wx.ID_ANY, u"Aplicar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer17.Add( self.btnApply, 0, wx.ALL, 5 )

		self.btnOk = wx.Button( self.m_panel4, wx.ID_ANY, u"Ok", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer17.Add( self.btnOk, 0, wx.ALL, 5 )


		bSizer11.Add( bSizer17, 0, wx.ALIGN_RIGHT, 5 )


		self.m_panel4.SetSizer( bSizer11 )
		self.m_panel4.Layout()
		bSizer11.Fit( self.m_panel4 )
		bSizer10.Add( self.m_panel4, 1, wx.EXPAND, 5 )


		self.SetSizer( bSizer10 )
		self.Layout()

		self.Centre( wx.BOTH )

		# Connect Events
		self.spinButtons.Bind( wx.EVT_SPINCTRL, self.onSpinButtonsCtrl )
		self.spinFields.Bind( wx.EVT_SPINCTRL, self.onSpinFieldsCtrl )
		self.btnCancel.Bind( wx.EVT_BUTTON, self.onBtnCancelClick )
		self.btnApply.Bind( wx.EVT_BUTTON, self.onBtnApplyClick )
		self.btnOk.Bind( wx.EVT_BUTTON, self.onBtnOkClick )

	def __del__( self ):
		pass


	# Virtual event handlers, override them in your derived class
	def onSpinButtonsCtrl( self, event ):
		event.Skip()

	def onSpinFieldsCtrl( self, event ):
		event.Skip()

	def onBtnCancelClick( self, event ):
		event.Skip()

	def onBtnApplyClick( self, event ):
		event.Skip()

	def onBtnOkClick( self, event ):
		event.Skip()


###########################################################################
## Class SerialConfig
###########################################################################

class SerialConfig ( wx.Frame ):

	def __init__( self, parent ):
		wx.Frame.__init__ ( self, parent, id = wx.ID_ANY, title = u"Configuração da conexão serial", pos = wx.DefaultPosition, size = wx.Size( 400,300 ), style = wx.DEFAULT_FRAME_STYLE|wx.TAB_TRAVERSAL )

		self.SetSizeHints( wx.Size( 400,300 ), wx.DefaultSize )

		bSizer17 = wx.BoxSizer( wx.VERTICAL )

		self.m_panel7 = wx.Panel( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TAB_TRAVERSAL )
		bSizer18 = wx.BoxSizer( wx.VERTICAL )

		fgSizer3 = wx.FlexGridSizer( 0, 2, 0, 0 )
		fgSizer3.SetFlexibleDirection( wx.BOTH )
		fgSizer3.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

		self.m_staticText3 = wx.StaticText( self.m_panel7, wx.ID_ANY, u"Período de notificação (ms)", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText3.Wrap( -1 )

		fgSizer3.Add( self.m_staticText3, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.spinCtrlNotificationPeriod = wx.SpinCtrl( self.m_panel7, wx.ID_ANY, u"250", wx.DefaultPosition, wx.DefaultSize, wx.SP_ARROW_KEYS, 1, 5000, 250 )
		fgSizer3.Add( self.spinCtrlNotificationPeriod, 0, wx.ALL, 5 )

		self.m_staticText4 = wx.StaticText( self.m_panel7, wx.ID_ANY, u"Baudrate", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText4.Wrap( -1 )

		fgSizer3.Add( self.m_staticText4, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		choiceBaudrateChoices = [ u"300", u"1200", u"2400", u"4800", u"9600", u"19200", u"34800", u"57600", u"74880", u"115200" ]
		self.choiceBaudrate = wx.Choice( self.m_panel7, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, choiceBaudrateChoices, 0 )
		self.choiceBaudrate.SetSelection( 4 )
		fgSizer3.Add( self.choiceBaudrate, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.EXPAND, 5 )

		self.m_staticText5 = wx.StaticText( self.m_panel7, wx.ID_ANY, u"Byte size", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText5.Wrap( -1 )

		fgSizer3.Add( self.m_staticText5, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		choiceBytesizeChoices = [ u"7", u"8", u"9" ]
		self.choiceBytesize = wx.Choice( self.m_panel7, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, choiceBytesizeChoices, 0 )
		self.choiceBytesize.SetSelection( 1 )
		fgSizer3.Add( self.choiceBytesize, 0, wx.ALL|wx.EXPAND|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.m_staticText6 = wx.StaticText( self.m_panel7, wx.ID_ANY, u"Parity", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText6.Wrap( -1 )

		fgSizer3.Add( self.m_staticText6, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		choiceParityChoices = [ u"None", u"Even", u"Odd" ]
		self.choiceParity = wx.Choice( self.m_panel7, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, choiceParityChoices, 0 )
		self.choiceParity.SetSelection( 0 )
		fgSizer3.Add( self.choiceParity, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.EXPAND, 5 )

		self.m_staticText7 = wx.StaticText( self.m_panel7, wx.ID_ANY, u"Stop bits", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText7.Wrap( -1 )

		fgSizer3.Add( self.m_staticText7, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL, 5 )

		choiceStopbitsChoices = [ u"1", u"2" ]
		self.choiceStopbits = wx.Choice( self.m_panel7, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, choiceStopbitsChoices, 0 )
		self.choiceStopbits.SetSelection( 0 )
		fgSizer3.Add( self.choiceStopbits, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.EXPAND, 5 )

		self.m_staticText8 = wx.StaticText( self.m_panel7, wx.ID_ANY, u"RTS/CTS", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText8.Wrap( -1 )

		fgSizer3.Add( self.m_staticText8, 0, wx.ALL|wx.ALIGN_BOTTOM, 5 )

		choiceRTSCTSChoices = [ u"Habilitado", u"Desabilitado" ]
		self.choiceRTSCTS = wx.Choice( self.m_panel7, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, choiceRTSCTSChoices, 0 )
		self.choiceRTSCTS.SetSelection( 1 )
		fgSizer3.Add( self.choiceRTSCTS, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.EXPAND, 5 )


		bSizer18.Add( fgSizer3, 1, wx.ALL|wx.ALIGN_CENTER_HORIZONTAL, 5 )

		self.m_staticline3 = wx.StaticLine( self.m_panel7, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.LI_HORIZONTAL )
		bSizer18.Add( self.m_staticline3, 0, wx.EXPAND |wx.ALL, 5 )

		bSizer19 = wx.BoxSizer( wx.HORIZONTAL )

		self.btnArduinoStandard = wx.Button( self.m_panel7, wx.ID_ANY, u"Padrão Arduino", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer19.Add( self.btnArduinoStandard, 0, wx.ALL, 5 )


		bSizer19.Add( ( 0, 0), 1, wx.EXPAND, 5 )

		self.btnCancel = wx.Button( self.m_panel7, wx.ID_ANY, u"Cancelar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer19.Add( self.btnCancel, 0, wx.ALL, 5 )

		self.btnApplyAndClose = wx.Button( self.m_panel7, wx.ID_ANY, u"Aplicar e fechar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer19.Add( self.btnApplyAndClose, 0, wx.ALL, 5 )


		bSizer18.Add( bSizer19, 0, wx.ALIGN_RIGHT|wx.ALL, 5 )


		self.m_panel7.SetSizer( bSizer18 )
		self.m_panel7.Layout()
		bSizer18.Fit( self.m_panel7 )
		bSizer17.Add( self.m_panel7, 1, wx.EXPAND, 5 )


		self.SetSizer( bSizer17 )
		self.Layout()

		self.Centre( wx.BOTH )

		# Connect Events
		self.spinCtrlNotificationPeriod.Bind( wx.EVT_SPINCTRL, self.onSpinCtrlNotificationPeriod )
		self.btnArduinoStandard.Bind( wx.EVT_BUTTON, self.onBtnArduinoStandard )
		self.btnCancel.Bind( wx.EVT_BUTTON, self.onBtnCancel )
		self.btnApplyAndClose.Bind( wx.EVT_BUTTON, self.onBtnApplyAndClose )

	def __del__( self ):
		pass


	# Virtual event handlers, override them in your derived class
	def onSpinCtrlNotificationPeriod( self, event ):
		event.Skip()

	def onBtnArduinoStandard( self, event ):
		event.Skip()

	def onBtnCancel( self, event ):
		event.Skip()

	def onBtnApplyAndClose( self, event ):
		event.Skip()


###########################################################################
## Class PlotPanelsConfig
###########################################################################

class PlotPanelsConfig ( wx.Frame ):

	def __init__( self, parent ):
		wx.Frame.__init__ ( self, parent, id = wx.ID_ANY, title = u"Configuração do painel de gráficos", pos = wx.DefaultPosition, size = wx.Size( 500,350 ), style = wx.DEFAULT_FRAME_STYLE|wx.TAB_TRAVERSAL )

		self.SetSizeHints( wx.DefaultSize, wx.DefaultSize )

		bSizer19 = wx.BoxSizer( wx.VERTICAL )

		self.m_panel7 = wx.Panel( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TAB_TRAVERSAL )
		bSizer23 = wx.BoxSizer( wx.VERTICAL )

		fgSizer4 = wx.FlexGridSizer( 1, 2, 0, 0 )
		fgSizer4.AddGrowableCol( 0 )
		fgSizer4.AddGrowableRow( 0 )
		fgSizer4.SetFlexibleDirection( wx.BOTH )
		fgSizer4.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

		bSizer20 = wx.BoxSizer( wx.VERTICAL )

		listBoxPlotsChoices = []
		self.listBoxPlots = wx.ListBox( self.m_panel7, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, listBoxPlotsChoices, 0 )
		bSizer20.Add( self.listBoxPlots, 1, wx.ALL|wx.EXPAND, 5 )


		fgSizer4.Add( bSizer20, 1, wx.EXPAND, 5 )

		bSizer21 = wx.BoxSizer( wx.VERTICAL )

		self.btnAdd = wx.Button( self.m_panel7, wx.ID_ANY, u"Adicionar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer21.Add( self.btnAdd, 0, wx.ALL|wx.EXPAND, 5 )

		self.btnEdit = wx.Button( self.m_panel7, wx.ID_ANY, u"Editar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer21.Add( self.btnEdit, 0, wx.ALL|wx.EXPAND, 5 )

		self.btnMoveUp = wx.Button( self.m_panel7, wx.ID_ANY, u"Mover para cima", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer21.Add( self.btnMoveUp, 0, wx.ALL|wx.EXPAND, 5 )

		self.btnMoveDown = wx.Button( self.m_panel7, wx.ID_ANY, u"Mover para baixo", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer21.Add( self.btnMoveDown, 0, wx.ALL|wx.EXPAND, 5 )

		self.btnDelete = wx.Button( self.m_panel7, wx.ID_ANY, u"Apagar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer21.Add( self.btnDelete, 0, wx.ALL|wx.EXPAND, 5 )


		fgSizer4.Add( bSizer21, 1, wx.EXPAND, 5 )


		bSizer23.Add( fgSizer4, 1, wx.EXPAND, 5 )

		self.m_staticline1 = wx.StaticLine( self.m_panel7, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.LI_HORIZONTAL )
		bSizer23.Add( self.m_staticline1, 0, wx.EXPAND |wx.ALL, 5 )

		bSizer25 = wx.BoxSizer( wx.HORIZONTAL )

		self.btnCancel = wx.Button( self.m_panel7, wx.ID_ANY, u"Cancelar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer25.Add( self.btnCancel, 0, wx.ALL, 5 )

		self.btnApply = wx.Button( self.m_panel7, wx.ID_ANY, u"Aplicar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer25.Add( self.btnApply, 0, wx.ALL, 5 )

		self.btnApplyAndClose = wx.Button( self.m_panel7, wx.ID_ANY, u"Aplicar e fechar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer25.Add( self.btnApplyAndClose, 0, wx.ALL, 5 )


		bSizer23.Add( bSizer25, 0, wx.ALIGN_RIGHT, 5 )


		self.m_panel7.SetSizer( bSizer23 )
		self.m_panel7.Layout()
		bSizer23.Fit( self.m_panel7 )
		bSizer19.Add( self.m_panel7, 1, wx.EXPAND, 5 )


		self.SetSizer( bSizer19 )
		self.Layout()

		self.Centre( wx.BOTH )

		# Connect Events
		self.listBoxPlots.Bind( wx.EVT_LISTBOX_DCLICK, self.onListBoxDClick )
		self.btnAdd.Bind( wx.EVT_BUTTON, self.onBtnAddClick )
		self.btnEdit.Bind( wx.EVT_BUTTON, self.onBtnEditClick )
		self.btnMoveUp.Bind( wx.EVT_BUTTON, self.onBtnMoveUpClick )
		self.btnMoveDown.Bind( wx.EVT_BUTTON, self.onBtnMoveDownClick )
		self.btnDelete.Bind( wx.EVT_BUTTON, self.onBtnDeleteClick )
		self.btnCancel.Bind( wx.EVT_BUTTON, self.onBtnCancelClick )
		self.btnApply.Bind( wx.EVT_BUTTON, self.onBtnApplyClick )
		self.btnApplyAndClose.Bind( wx.EVT_BUTTON, self.onBtnApplyAndCloseClick )

	def __del__( self ):
		pass


	# Virtual event handlers, override them in your derived class
	def onListBoxDClick( self, event ):
		event.Skip()

	def onBtnAddClick( self, event ):
		event.Skip()

	def onBtnEditClick( self, event ):
		event.Skip()

	def onBtnMoveUpClick( self, event ):
		event.Skip()

	def onBtnMoveDownClick( self, event ):
		event.Skip()

	def onBtnDeleteClick( self, event ):
		event.Skip()

	def onBtnCancelClick( self, event ):
		event.Skip()

	def onBtnApplyClick( self, event ):
		event.Skip()

	def onBtnApplyAndCloseClick( self, event ):
		event.Skip()


###########################################################################
## Class PlotConfig
###########################################################################

class PlotConfig ( wx.Frame ):

	def __init__( self, parent ):
		wx.Frame.__init__ ( self, parent, id = wx.ID_ANY, title = u"Configuração de gráfico", pos = wx.DefaultPosition, size = wx.Size( 500,520 ), style = wx.DEFAULT_FRAME_STYLE|wx.TAB_TRAVERSAL )

		self.SetSizeHints( wx.DefaultSize, wx.DefaultSize )

		bSizer22 = wx.BoxSizer( wx.VERTICAL )

		self.m_panel8 = wx.Panel( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.TAB_TRAVERSAL )
		bSizer23 = wx.BoxSizer( wx.VERTICAL )

		fgSizer5 = wx.FlexGridSizer( 0, 2, 0, 0 )
		fgSizer5.AddGrowableCol( 1 )
		fgSizer5.SetFlexibleDirection( wx.BOTH )
		fgSizer5.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

		self.m_staticText9 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Título", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText9.Wrap( -1 )

		fgSizer5.Add( self.m_staticText9, 0, wx.ALL|wx.ALIGN_RIGHT|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.txtTitle = wx.TextCtrl( self.m_panel8, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
		fgSizer5.Add( self.txtTitle, 0, wx.ALL|wx.EXPAND|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.m_staticText10 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Título X", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText10.Wrap( -1 )

		fgSizer5.Add( self.m_staticText10, 0, wx.ALL|wx.ALIGN_RIGHT|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.txtXTitle = wx.TextCtrl( self.m_panel8, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
		fgSizer5.Add( self.txtXTitle, 0, wx.ALL|wx.EXPAND|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.m_staticText11 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Título Y", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText11.Wrap( -1 )

		fgSizer5.Add( self.m_staticText11, 0, wx.ALL|wx.ALIGN_RIGHT|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.txtYTitle = wx.TextCtrl( self.m_panel8, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, 0 )
		fgSizer5.Add( self.txtYTitle, 0, wx.ALL|wx.EXPAND, 5 )


		bSizer23.Add( fgSizer5, 1, wx.EXPAND|wx.ALL, 5 )

		fgSizer6 = wx.FlexGridSizer( 0, 2, 0, 0 )
		fgSizer6.SetFlexibleDirection( wx.BOTH )
		fgSizer6.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

		self.m_staticText12 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Comando", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText12.Wrap( -1 )

		fgSizer6.Add( self.m_staticText12, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.ALIGN_RIGHT, 5 )

		self.spinCMD = wx.SpinCtrl( self.m_panel8, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.ALIGN_RIGHT|wx.SP_ARROW_KEYS, 0, 10000, 1 )
		fgSizer6.Add( self.spinCMD, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.EXPAND, 5 )

		self.m_staticText13 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Coluna X", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText13.Wrap( -1 )

		fgSizer6.Add( self.m_staticText13, 0, wx.ALL|wx.ALIGN_RIGHT|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.spinXCol = wx.SpinCtrl( self.m_panel8, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.ALIGN_RIGHT|wx.SP_ARROW_KEYS, 0, 10000, 2 )
		fgSizer6.Add( self.spinXCol, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.EXPAND, 5 )

		self.m_staticText14 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Coluna Y", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText14.Wrap( -1 )

		fgSizer6.Add( self.m_staticText14, 0, wx.ALL|wx.ALIGN_RIGHT|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.spinYCol = wx.SpinCtrl( self.m_panel8, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.ALIGN_RIGHT|wx.SP_ARROW_KEYS, 0, 10000, 3 )
		fgSizer6.Add( self.spinYCol, 0, wx.ALL|wx.EXPAND, 5 )

		self.m_staticText15 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Multiplicador X", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText15.Wrap( -1 )

		fgSizer6.Add( self.m_staticText15, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.ALIGN_RIGHT, 5 )

		self.txtXMul = wx.TextCtrl( self.m_panel8, wx.ID_ANY, u"1.00", wx.DefaultPosition, wx.DefaultSize, wx.TE_RIGHT )
		fgSizer6.Add( self.txtXMul, 0, wx.ALL|wx.EXPAND, 5 )

		self.m_staticText16 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Multiplicador Y", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText16.Wrap( -1 )

		fgSizer6.Add( self.m_staticText16, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.ALIGN_RIGHT, 5 )

		self.txtYMul = wx.TextCtrl( self.m_panel8, wx.ID_ANY, u"1.00", wx.DefaultPosition, wx.DefaultSize, wx.TE_RIGHT )
		fgSizer6.Add( self.txtYMul, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.EXPAND, 5 )

		self.m_staticText17 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Filtro", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText17.Wrap( -1 )

		fgSizer6.Add( self.m_staticText17, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.ALIGN_RIGHT, 5 )

		choiceFilterChoices = [ u"Nenhum", u"Amostral", u"Últimos pontos" ]
		self.choiceFilter = wx.Choice( self.m_panel8, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, choiceFilterChoices, 0 )
		self.choiceFilter.SetSelection( 1 )
		fgSizer6.Add( self.choiceFilter, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.EXPAND, 5 )

		self.m_staticText18 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Máx. pontos", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText18.Wrap( -1 )

		fgSizer6.Add( self.m_staticText18, 0, wx.ALL|wx.ALIGN_RIGHT|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.spinMaxPoints = wx.SpinCtrl( self.m_panel8, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.SP_ARROW_KEYS, 10, 100000, 1000 )
		fgSizer6.Add( self.spinMaxPoints, 0, wx.ALL|wx.EXPAND, 5 )

		self.m_staticText19 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Estilo", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText19.Wrap( -1 )

		fgSizer6.Add( self.m_staticText19, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.ALIGN_RIGHT, 5 )

		choiceStyleChoices = [ u"Linha", u"Pontos", u"Tracejado", u"Linha e pontos" ]
		self.choiceStyle = wx.Choice( self.m_panel8, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, choiceStyleChoices, 0 )
		self.choiceStyle.SetSelection( 0 )
		fgSizer6.Add( self.choiceStyle, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.EXPAND, 5 )

		self.m_staticText20 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"Fonte", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText20.Wrap( -1 )

		fgSizer6.Add( self.m_staticText20, 0, wx.ALL|wx.ALIGN_RIGHT|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.spinFontSize = wx.SpinCtrl( self.m_panel8, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.ALIGN_RIGHT|wx.SP_ARROW_KEYS, 6, 100, 12 )
		fgSizer6.Add( self.spinFontSize, 0, wx.ALL|wx.ALIGN_CENTER_VERTICAL|wx.EXPAND, 5 )

		self.m_staticText21 = wx.StaticText( self.m_panel8, wx.ID_ANY, u"DPI", wx.DefaultPosition, wx.DefaultSize, 0 )
		self.m_staticText21.Wrap( -1 )

		fgSizer6.Add( self.m_staticText21, 0, wx.ALL|wx.ALIGN_RIGHT|wx.ALIGN_CENTER_VERTICAL, 5 )

		self.spinDPI = wx.SpinCtrl( self.m_panel8, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.ALIGN_RIGHT|wx.SP_ARROW_KEYS, 25, 1000, 75 )
		fgSizer6.Add( self.spinDPI, 0, wx.ALL|wx.EXPAND, 5 )


		bSizer23.Add( fgSizer6, 0, wx.ALIGN_CENTER_HORIZONTAL, 5 )

		self.m_staticline2 = wx.StaticLine( self.m_panel8, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.LI_HORIZONTAL )
		bSizer23.Add( self.m_staticline2, 0, wx.EXPAND |wx.ALL, 5 )

		bSizer24 = wx.BoxSizer( wx.HORIZONTAL )

		self.btnCancel = wx.Button( self.m_panel8, wx.ID_ANY, u"Cancelar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer24.Add( self.btnCancel, 0, wx.ALL, 5 )

		self.btnApply = wx.Button( self.m_panel8, wx.ID_ANY, u"Aplicar", wx.DefaultPosition, wx.DefaultSize, 0 )
		bSizer24.Add( self.btnApply, 0, wx.ALL, 5 )


		bSizer23.Add( bSizer24, 0, wx.ALIGN_RIGHT, 5 )


		self.m_panel8.SetSizer( bSizer23 )
		self.m_panel8.Layout()
		bSizer23.Fit( self.m_panel8 )
		bSizer22.Add( self.m_panel8, 1, wx.EXPAND, 5 )


		self.SetSizer( bSizer22 )
		self.Layout()

		self.Centre( wx.BOTH )

		# Connect Events
		self.choiceFilter.Bind( wx.EVT_CHOICE, self.onChoiceFilter )
		self.btnCancel.Bind( wx.EVT_BUTTON, self.onBtnCancelClick )
		self.btnApply.Bind( wx.EVT_BUTTON, self.onBtnApplyClick )

	def __del__( self ):
		pass


	# Virtual event handlers, override them in your derived class
	def onChoiceFilter( self, event ):
		event.Skip()

	def onBtnCancelClick( self, event ):
		event.Skip()

	def onBtnApplyClick( self, event ):
		event.Skip()


