// ============================================================
//  PS5 Payloads (14.23) - configuration
//  This is a STANDALONE payload page: jailbreak is already done,
//  you just open this in the PS5 browser and launch payloads.
//  Edit only this file.
// ============================================================
window.HOST_CONFIG = {

  TARGET_FW: "14.23",
  JB_NAME:   "Elnino",
  CREDIT:    "",   // optional line shown in the footer

  // How a payload launches when you tap a card.
  //   - If your setup leaves a resident in-browser loader, set its global
  //     function name here. The page calls  <LOADER_HOOK>(path, payloadObj).
  //   - If there's no in-browser loader, leave it: the page just verifies the
  //     .elf is reachable over HTTP (use send_payload.py to push over the network).
  LOADER_HOOK: "loadPayload",
  loadPayload: null,   // or set a function(path, p){ ... } to fully customise

  // Payload buttons. cat: loader | server | app | dev | tool  (sets icon + filter)
  // path is relative to this page; drop the matching .elf in payloads/.
  PAYLOADS: [
    { name:"PLDMGR",        cat:"loader", icon:"📂", tag:"Payload Mgr", path:"payloads/pldmgr.elf",
      desc:"On-screen Payload Manager - run other payloads from USB/network." },
    { name:"etaHEN",        cat:"loader", icon:"⚡", path:"payloads/etahen.elf",
      desc:"Homebrew enabler, payload loader, FTP, toolbox and app daemons." },
    { name:"Elf Loader",    cat:"loader", icon:"🧩", tag:"elfldr", path:"payloads/elfldr.elf",
      desc:"Minimal network ELF loader (listens for payloads)." },

    { name:"FTP Server",    cat:"server", icon:"📡", path:"payloads/ftp.elf",
      desc:"On-console FTP for browsing/transferring files over the LAN." },
    { name:"Klog Server",   cat:"server", icon:"📝", tag:"klogsrv", path:"payloads/klogsrv.elf",
      desc:"Streams the kernel log to your PC for debugging." },
    { name:"Shell Server",  cat:"server", icon:"💻", tag:"shsrv", path:"payloads/shsrv.elf",
      desc:"Remote shell access to the console." },
    { name:"Web Server",    cat:"server", icon:"🌐", tag:"websrv", path:"payloads/websrv.elf",
      desc:"Serve/manage files from the console over HTTP." },

    { name:"ItemzFlow",     cat:"app",    icon:"🎮", path:"payloads/itemzflow.elf",
      desc:"Game and backup manager UI." },

    { name:"Kernel Dumper", cat:"dev",    icon:"🧬", tag:"kdump", path:"payloads/kdump.elf",
      desc:"Dump the decrypted kernel." },
    { name:"Info / Toolbox",cat:"dev",    icon:"🧰", tag:"toolbox", path:"payloads/toolbox.elf",
      desc:"System info and misc developer utilities." }
  ]
};
