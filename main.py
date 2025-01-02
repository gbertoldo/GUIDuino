import wx
import GUIDuino
import wxpserial

if __name__ == '__main__':
  
  # Initializes the wxpserial module in case of using the multiprocessing library
  wxpserial.init()

  app = wx.App()
  frm = GUIDuino.MainFrame(None)
  frm.SetIcon(wx.Icon(GUIDuino.resource_path("./fig/guiduino.png")))
  frm.Show()

  app.MainLoop()