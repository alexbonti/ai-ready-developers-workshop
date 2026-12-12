using System; using System.Runtime.InteropServices;
public static class SI {
  [StructLayout(LayoutKind.Sequential)] struct KI { public ushort vk; public ushort scan; public uint flags; public uint time; public IntPtr extra; }
  [StructLayout(LayoutKind.Sequential)] struct MI { public int dx; public int dy; public uint data; public uint flags; public uint time; public IntPtr extra; }
  [StructLayout(LayoutKind.Explicit)] struct U { [FieldOffset(0)] public KI k; [FieldOffset(0)] public MI m; }
  [StructLayout(LayoutKind.Sequential)] struct INPUT { public uint type; public U u; }
  [DllImport("user32.dll", SetLastError=true)] static extern uint SendInput(uint n, INPUT[] i, int size);
  static void Send(ushort vk, ushort scan, uint flags) { var a = new INPUT[1]; a[0].type = 1; a[0].u.k.vk = vk; a[0].u.k.scan = scan; a[0].u.k.flags = flags; SendInput(1, a, Marshal.SizeOf(typeof(INPUT))); }
  public static void Down(ushort vk) { Send(vk, 0, IsExt(vk) ? 1u : 0u); }
  public static void Up(ushort vk) { Send(vk, 0, (IsExt(vk) ? 1u : 0u) | 2u); }
  static bool IsExt(ushort vk) { return vk == 0x23 || vk == 0x24 || vk == 0x2E || (vk >= 0x21 && vk <= 0x28); }
  public static void Text(string s) { foreach (char c in s) { if (c == '\n') { Down(0x0D); Up(0x0D); continue; } Send(0, c, 4); Send(0, c, 4 | 2); System.Threading.Thread.Sleep(4); } }
  public static void Combo(ushort[] mods, ushort vk) { foreach (var m in mods) Down(m); Down(vk); Up(vk); for (int i = mods.Length - 1; i >= 0; i--) Up(mods[i]); }
}
