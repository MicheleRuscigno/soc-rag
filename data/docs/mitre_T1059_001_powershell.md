SOURCE_URL: https://attack.mitre.org/techniques/T1059/001/

Adversaries may abuse PowerShell commands and scripts for execution. PowerShell is a powerful interactive command-line interface and scripting environment included in the Windows operating system.<sup>\[1\]</sup> PowerShell can also be installed on Linux and macOS.<sup>\[2\]</sup> Adversaries can use PowerShell to perform a number of actions, including discovery of information and execution of code. Examples include the `Start-Process` cmdlet which can be used to run an executable and the `Invoke-Command` cmdlet which runs a command locally or on a remote computer (though administrator permissions are required to use PowerShell to connect to remote systems).

PowerShell may also be used to download and run executables from the Internet, which can be executed from disk or in memory without touching disk.

A number of PowerShell-based offensive testing tools are available, including Empire,  PowerSploit, PoshC2, and PSAttack.<sup>\[3\]</sup>

PowerShell commands/scripts can also be executed without directly invoking the `powershell.exe` binary through interfaces to PowerShell's underlying `System.Management.Automation` assembly DLL exposed through the .NET framework and Windows Common Language Interface (CLI).<sup>\[4\]</sup><sup>\[5\]</sup><sup>\[6\]</sup>

| ID | Name | Description | 
|---|---|---|
| C0025 | 2016 Ukraine Electric Power Attack | During the 2016 Ukraine Electric Power Attack, Sandworm Team used PowerShell scripts to run a credential harvesting tool in memory to evade defenses.<sup>\[7\]</sup> | 
| C0034 | 2022 Ukraine Electric Power Attack | During the 2022 Ukraine Electric Power Attack, Sandworm Team utilized a PowerShell utility called TANKTRAP to spread and launch a wiper using Windows Group Policy.<sup>\[8\]</sup> | 
| S0677 | AADInternals | AADInternals is written and executed via PowerShell.<sup>\[9\]</sup> | 
| C0064 | AI-Assisted Breach of Mexico's Government Infrastructure | During the AI-Assisted Breach of Mexico's Government Infrastructure, the adversary tasked Claude Code to use `ntlmrelay.py` to execute a base64-encoded PowerShell payload on five domain controllers.<sup>\[10\]</sup> During the AI-Assisted Breach of Mexico's Government Infrastructure, the adversary utilized base64-encoded PowerShell payloads against victim servers.<sup>\[10\]</sup> | 
| S1129 | Akira | Akira will execute PowerShell commands to delete system volume shadow copies.<sup>\[11\]</sup><sup>\[12\]</sup> | 
| G1024 | Akira | Akira has used PowerShell scripts for credential harvesting and privilege escalation.<sup>\[13\]</sup> | 
| S0622 | AppleSeed | AppleSeed has the ability to execute its payload via PowerShell.<sup>\[14\]</sup> | 
| G0099 | APT-C-36 | APT-C-36 has used PowerShell in malware execution including as part of fileless attack chains to download additional payloads.<sup>\[15\]</sup><sup>\[16\]</sup> | 
| G0073 | APT19 | APT19 used PowerShell commands to execute payloads.<sup>\[17\]</sup> | 
| G0007 | APT28 | APT28 downloads and executes PowerShell scripts and performs PowerShell commands.<sup>\[18\]</sup><sup>\[19\]</sup><sup>\[20\]</sup> | 
| C0051 | APT28 Nearest Neighbor Campaign | During APT28 Nearest Neighbor Campaign, APT28 used PowerShell cmdlet `Get-ChildItem` to access credentials, among other PowerShell functions deployed.<sup>\[21\]</sup> | 
| G0016 | APT29 | APT29 has used encoded PowerShell scripts uploaded to CozyCar installations to download and install SeaDuke.<sup>\[22\]</sup><sup>\[23\]</sup><sup>\[24\]</sup><sup>\[25\]</sup> | 
| G0022 | APT3 | APT3 has used PowerShell on victim systems to download and run payloads after exploitation.<sup>\[26\]</sup> | 
| G0050 | APT32 | APT32 has used PowerShell-based tools, PowerShell one-liners, and shellcode loaders for execution.<sup>\[27\]</sup><sup>\[28\]</sup><sup>\[29\]</sup> | 
| G0064 | APT33 | APT33 has utilized PowerShell to download files from the C2 server and run various scripts. <sup>\[30\]</sup><sup>\[31\]</sup> | 
| G0082 | APT38 | APT38 has used PowerShell to execute commands and other operational tasks.<sup>\[32\]</sup><sup>\[33\]</sup> APT38 has also used PowerShell to establish persistence and establish C2 communication on compromised hosts.<sup>\[34\]</sup> | 
| G0087 | APT39 | APT39 has used PowerShell to execute malicious code.<sup>\[35\]</sup><sup>\[36\]</sup> | 
| G0096 | APT41 | APT41 leveraged PowerShell to deploy malware families in victims’ environments.<sup>\[37\]</sup><sup>\[38\]</sup> | 
| G1044 | APT42 | APT42 has downloaded and executed PowerShell payloads.<sup>\[39\]</sup> | 
| G1023 | APT5 | APT5 has used PowerShell to accomplish tasks within targeted environments.<sup>\[40\]</sup> | 
| G0143 | Aquatic Panda | Aquatic Panda has downloaded additional scripts and executed Base64 encoded commands in PowerShell.<sup>\[41\]</sup> | 
| S0129 | AutoIt backdoor | AutoIt backdoor downloads a PowerShell script that decodes to a typical shellcode loader.<sup>\[42\]</sup> | 
| S1081 | BADHATCH | BADHATCH can utilize `powershell.exe` to execute commands on a compromised host.<sup>\[43\]</sup><sup>\[44\]</sup> | 
| S0234 | Bandook | Bandook has used PowerShell loaders as part of execution.<sup>\[45\]</sup> | 
| S0534 | Bazar | Bazar can execute a PowerShell script received from C2.<sup>\[46\]</sup><sup>\[47\]</sup> | 
| S1070 | Black Basta | Black Basta has used PowerShell scripts for discovery and to execute files over the network.<sup>\[48\]</sup><sup>\[49\]</sup><sup>\[50\]</sup> | 
| G1043 | BlackByte | BlackByte used encoded PowerShell commands during operations.<sup>\[51\]</sup> BlackByte has used remote PowerShell commands in victim networks.<sup>\[52\]</sup> | 
| S0521 | BloodHound | BloodHound can use PowerShell to pull Active Directory information from the target environment.<sup>\[53\]</sup> | 
| G0108 | Blue Mockingbird | Blue Mockingbird has used PowerShell reverse TCP shells to issue interactive commands over a network connection.<sup>\[54\]</sup> | 
| S0360 | BONDUPDATER | BONDUPDATER is written in PowerShell.<sup>\[55\]</sup><sup>\[56\]</sup> | 
| G0060 | BRONZE BUTLER | BRONZE BUTLER has used PowerShell for execution.<sup>\[57\]</sup> | 
| S1039 | Bumblebee | Bumblebee can use PowerShell for execution.<sup>\[58\]</sup> | 
| C0018 | C0018 | During C0018, the threat actors used encoded PowerShell scripts for execution.<sup>\[59\]</sup><sup>\[60\]</sup> | 
| C0021 | C0021 | During C0021, the threat actors used obfuscated PowerShell to extract an encoded payload from within an .LNK file.<sup>\[61\]</sup><sup>\[62\]</sup> | 
| C0032 | C0032 | During the C0032 campaign, TEMP.Veles used PowerShell to perform timestomping.<sup>\[63\]</sup> | 
| S0674 | CharmPower | CharmPower can use PowerShell for payload execution and C2 communication.<sup>\[64\]</sup> | 
| G0114 | Chimera | Chimera has used PowerShell scripts to execute malicious payloads and the DSInternals PowerShell module to make use of Active Directory features.<sup>\[65\]</sup><sup>\[66\]</sup> | 
| S1149 | CHIMNEYSWEEP | CHIMNEYSWEEP can invoke the PowerShell command             `[Reflection.Assembly]::LoadFile(\"%s\")\n$i=\"\"\n$r=[%s]::%s(\"%s\",[ref] $i)\necho $r,$i\n` to execute secondary payloads.<sup>\[67\]</sup> | 
| G1021 | Cinnamon Tempest | Cinnamon Tempest has used PowerShell to communicate with C2, download files, and execute reconnaissance commands.<sup>\[68\]</sup> | 
| S0660 | Clambling | The Clambling dropper can use PowerShell to download the malware.<sup>\[69\]</sup> | 
| G0080 | Cobalt Group | Cobalt Group has used powershell.exe to download and execute scripts.<sup>\[70\]</sup><sup>\[71\]</sup><sup>\[72\]</sup><sup>\[73\]</sup><sup>\[74\]</sup><sup>\[75\]</sup> | 
| S0154 | Cobalt Strike | Cobalt Strike can execute a payload on a remote host with PowerShell. This technique does not write any data to disk.<sup>\[76\]</sup><sup>\[77\]</sup> Cobalt Strike can also use PowerSploit and other scripting frameworks to perform execution.<sup>\[78\]</sup><sup>\[79\]</sup><sup>\[80\]</sup><sup>\[81\]</sup> | 
| S0126 | ComRAT | ComRAT has used PowerShell to load itself every time a user logs in to the system. ComRAT can execute PowerShell scripts loaded into memory or from the file system.<sup>\[82\]</sup><sup>\[83\]</sup> | 
| G0142 | Confucius | Confucius has used PowerShell to execute malicious files and payloads.<sup>\[84\]</sup> | 
| S0591 | ConnectWise | ConnectWise can be used to execute PowerShell commands on target machines.<sup>\[85\]</sup> | 
| G0052 | CopyKittens | CopyKittens has used PowerShell Empire.<sup>\[86\]</sup> | 
| S1155 | Covenant | Covenant can create PowerShell-based launchers for Grunt installation.<sup>\[87\]</sup> | 
| S0488 | CrackMapExec | CrackMapExec can execute PowerShell commands via WMI.<sup>\[88\]</sup> | 
| S1023 | CreepyDrive | CreepyDrive can use Powershell for execution, including the cmdlets `Invoke-WebRequest` and `Invoke-Expression`.<sup>\[89\]</sup> | 
| S1024 | CreepySnail | CreepySnail can use PowerShell for execution, including the cmdlets `Invoke-WebRequst` and `Invoke-Expression`.<sup>\[89\]</sup> | 
| S0625 | Cuba | Cuba has been dropped onto systems and used for lateral movement via obfuscated PowerShell scripts.<sup>\[90\]</sup> | 
| G1012 | CURIUM | CURIUM has leveraged PowerShell scripts for initial process execution and data gathering in victim environments.<sup>\[91\]</sup> | 
| G1034 | Daggerfly | Daggerfly used PowerShell to download and execute remote-hosted files on victim systems.<sup>\[92\]</sup> | 
| S1111 | DarkGate | DarkGate has used PowerShell to create a remote shell.<sup>\[93\]</sup> | 
| G0079 | DarkHydrus | DarkHydrus leveraged PowerShell to download and execute additional scripts for execution.<sup>\[94\]</sup><sup>\[95\]</sup> | 
| G0105 | DarkVishnya | DarkVishnya used PowerShell to create shellcode loaders.<sup>\[96\]</sup> | 
| S0673 | DarkWatchman | DarkWatchman can execute PowerShell commands and has used PowerShell to execute a keylogger.<sup>\[97\]</sup> | 
| G0009 | Deep Panda | Deep Panda has used PowerShell scripts to download and execute programs in memory, without writing to disk.<sup>\[98\]</sup> | 
| S0354 | Denis | Denis has a version written in PowerShell.<sup>\[29\]</sup> | 
| S0695 | Donut | Donut can generate shellcode outputs that execute via PowerShell.<sup>\[99\]</sup> | 
| S0186 | DownPaper | DownPaper uses PowerShell for execution.<sup>\[100\]</sup> | 
| G0035 | Dragonfly | Dragonfly has used PowerShell scripts for execution.<sup>\[101\]</sup><sup>\[102\]</sup> | 
| G1006 | Earth Lusca | Earth Lusca has used PowerShell to execute commands.<sup>\[103\]</sup> | 
| S0554 | Egregor | Egregor has used an encoded PowerShell command by a service created by Cobalt Strike for lateral movement.<sup>\[104\]</sup> | 
| G1003 | Ember Bear | Ember Bear has used PowerShell commands to gather information from compromised systems,  such as email servers.<sup>\[105\]</sup> | 
| S0367 | Emotet | Emotet has used Powershell to retrieve the malicious payload and download additional resources like Mimikatz. <sup>\[106\]</sup><sup>\[107\]</sup><sup>\[108\]</sup><sup>\[109\]</sup><sup>\[110\]</sup> | 
| S0363 | Empire | Empire leverages PowerShell for the majority of its client-side agent tasks. Empire also contains the ability to conduct PowerShell remoting with the `Invoke-PSRemoting` module.<sup>\[111\]</sup><sup>\[112\]</sup> | 
| S0512 | FatDuke | FatDuke has the ability to execute PowerShell scripts.<sup>\[113\]</sup> | 
| S0679 | Ferocious | Ferocious can use PowerShell scripts for execution.<sup>\[114\]</sup> | 
| G0051 | FIN10 | FIN10 uses PowerShell for execution as well as PowerShell Empire to establish persistence.<sup>\[115\]</sup><sup>\[111\]</sup> | 
| G1016 | FIN13 | FIN13 has used PowerShell commands to obtain DNS data from a compromised network.<sup>\[116\]</sup> | 
| G0037 | FIN6 | FIN6 has used PowerShell to gain access to merchant's networks, and a Metasploit PowerShell module to download and execute shellcode and to set up a local listener.<sup>\[117\]</sup><sup>\[118\]</sup><sup>\[119\]</sup> | 
| G0046 | FIN7 | FIN7 used a PowerShell script to launch shellcode that retrieved an additional payload.<sup>\[120\]</sup><sup>\[121\]</sup><sup>\[122\]</sup><sup>\[123\]</sup><sup>\[124\]</sup> Additionally, FIN7 has executed a custom obfuscation of the shellcode invoker in PowerSploit called POWERTRASH.<sup>\[125\]</sup> | 
| G0061 | FIN8 | FIN8's malicious spearphishing payloads are executed as PowerShell. FIN8 has also used PowerShell for lateral movement and credential access.<sup>\[126\]</sup><sup>\[127\]</sup><sup>\[128\]</sup><sup>\[129\]</sup> | 
| S0381 | FlawedAmmyy | FlawedAmmyy has used PowerShell to execute commands.<sup>\[130\]</sup> | 
| G0117 | Fox Kitten | Fox Kitten has used PowerShell scripts to access credential data.<sup>\[131\]</sup> | 
| C0001 | Frankenstein | During Frankenstein, the threat actors used PowerShell to run a series of Base64-encoded commands that acted as a stager and enumerated hosts.<sup>\[132\]</sup> | 
| G0093 | GALLIUM | GALLIUM used PowerShell for execution to assist in lateral movement as well as for dumping credentials stored on compromised machines.<sup>\[133\]</sup> | 
| G0084 | Gallmaker | Gallmaker used PowerShell to download additional payloads and for execution.<sup>\[134\]</sup> | 
| G0047 | Gamaredon Group | Gamaredon Group has used obfuscated PowerShell scripts for staging.<sup>\[135\]</sup><sup>\[136\]</sup> Additionally, (LinkById : G0047) has used PowerShell based tools later in its attack chain.<sup>\[137\]</sup> Additionally, Gamaredon Group has used the PowerShell cmdlet `Get-Command` to download and execute the next stage payload.<sup>\[138\]</sup> | 
| S1117 | GLASSTOKEN | GLASSTOKEN can use PowerShell for command execution.<sup>\[139\]</sup> | 
| G0115 | GOLD SOUTHFIELD | GOLD SOUTHFIELD has staged and executed PowerShell scripts on compromised hosts.<sup>\[140\]</sup> | 
| S1138 | Gootloader | Gootloader can use an encoded PowerShell stager to write to the Registry for persistence.<sup>\[141\]</sup><sup>\[142\]</sup> | 
| G0078 | Gorgon Group | Gorgon Group malware can use PowerShell commands to download and execute a payload and open a decoy document on the victim’s machine.<sup>\[143\]</sup> | 
| S0417 | GRIFFON | GRIFFON has used PowerShell to execute the Meterpreter downloader TinyMet.<sup>\[144\]</sup> | 
| G0125 | HAFNIUM | HAFNIUM has used the Exchange Power Shell module `Set-OabVirtualDirectoryPowerShell` to export mailbox data.<sup>\[145\]</sup><sup>\[146\]</sup> | 
| S0151 | HALFBAKED | HALFBAKED can execute PowerShell scripts.<sup>\[120\]</sup> | 
| S0037 | HAMMERTOSS | HAMMERTOSS is known to use PowerShell.<sup>\[147\]</sup> | 
| S0499 | Hancitor | Hancitor has used PowerShell to execute commands.<sup>\[148\]</sup> | 
| S1229 | Havoc | Havoc can facilitate the execution of PowerShell commands.<sup>\[149\]</sup> | 
| S0170 | Helminth | One version of Helminth uses a PowerShell script.<sup>\[150\]</sup> | 
| G1001 | HEXANE | HEXANE has used PowerShell-based tools and scripts for discovery and collection on compromised hosts.<sup>\[151\]</sup><sup>\[152\]</sup><sup>\[153\]</sup> | 
| C0038 | HomeLand Justice | During HomeLand Justice, threat actors used PowerShell cmdlets New-MailboxSearch and Get-Recipient for discovery.<sup>\[154\]</sup><sup>\[155\]</sup> | 
| G0100 | Inception | Inception has used PowerShell to execute malicious commands and payloads.<sup>\[156\]</sup><sup>\[157\]</sup> | 
| G0119 | Indrik Spider | Indrik Spider has used PowerShell Empire for execution of malware.<sup>\[158\]</sup><sup>\[159\]</sup> | 
| S1245 | InvisibleFerret | InvisibleFerret has utilized a PowerShell script created in the victim’s home directory named "conf.ps1" that is used to modify configuration files for AnyDesk remote services.<sup>\[160\]</sup> | 
| S1132 | IPsec Helper | IPsec Helper can run arbitrary PowerShell commands passed to it.<sup>\[161\]</sup> | 
| S0389 | JCry | JCry has used PowerShell to execute payloads.<sup>\[162\]</sup> | 
| S0648 | JSS Loader | JSS Loader has the ability to download and execute PowerShell scripts.<sup>\[163\]</sup> | 
| C0044 | Juicy Mix | During Juicy Mix, OilRig used a PowerShell script to steal credentials.<sup>\[164\]</sup> | 
| S0387 | KeyBoy | KeyBoy uses PowerShell commands to download and execute payloads.<sup>\[165\]</sup> | 
| S0526 | KGH\_SPY | KGH\_SPY can execute PowerShell commands on the victim's machine.<sup>\[166\]</sup> | 
| G0094 | Kimsuky | Kimsuky has executed a variety of PowerShell scripts including Invoke-Mimikatz.<sup>\[167\]</sup><sup>\[168\]</sup><sup>\[169\]</sup><sup>\[170\]</sup><sup>\[171\]</sup><sup>\[172\]</sup> Kimsuky has also utilized PowerShell scripts for execution, persistence, and defense evasion.<sup>\[173\]</sup> Kimsuky has leveraged PowerShell’s cmdlet `Expand-Archive` to extract contents of zip files into the same directory.<sup>\[172\]</sup> Kimsuky has employed ClickFix type tactics enticing victims to copy and paste malicious PowerShell commands and scripts, where the scripts ultimately led to QuasarRAT.<sup>\[174\]</sup> | 
| S0250 | Koadic | Koadic has used PowerShell to establish persistence.<sup>\[175\]</sup> | 
| S0669 | KOCTOPUS | KOCTOPUS has used PowerShell commands to download additional files.<sup>\[175\]</sup> | 
| S0356 | KONNI | KONNI used PowerShell to download and execute a specific 64-bit version of the malware.<sup>\[176\]</sup><sup>\[177\]</sup> | 
| G0032 | Lazarus Group | Lazarus Group has used PowerShell to execute commands and malicious code.<sup>\[178\]</sup> | 
| G0140 | LazyScripter | LazyScripter has used PowerShell scripts to execute malicious code.<sup>\[175\]</sup> | 
| S9039 | LazyWiper | LazyWiper has used PowerShell to enable data destruction on targeted systems.<sup>\[179\]</sup> | 
| G0065 | Leviathan | Leviathan has used PowerShell for execution.<sup>\[180\]</sup><sup>\[181\]</sup><sup>\[182\]</sup><sup>\[183\]</sup> | 
| S0680 | LitePower | LitePower can use a PowerShell script to execute commands.<sup>\[114\]</sup> | 
| S0681 | Lizar | Lizar has used PowerShell scripts.<sup>\[184\]</sup> | 
| S1199 | LockBit 2.0 | LockBit 2.0 can use the PowerShell module `InvokeGPUpdate` to modify Group Policy.<sup>\[185\]</sup><sup>\[186\]</sup> | 
| S1202 | LockBit 3.0 | LockBit 3.0 can use PowerShell to apply Group Policy changes.<sup>\[187\]</sup> | 
| S0447 | Lokibot | Lokibot has used PowerShell commands embedded inside batch scripts.<sup>\[188\]</sup> | 
| S9036 | LP-Notes | LP-Notes has been downloaded and executed by PowerShell’s`Invoke-WebRequest` and `Invoke-Expression` cmdlets.<sup>\[189\]</sup> | 
| S1213 | Lumma Stealer | Lumma Stealer has used PowerShell for initial user execution and other fuctions.<sup>\[190\]</sup><sup>\[191\]</sup><sup>\[192\]</sup><sup>\[193\]</sup> | 
| S1141 | LunarWeb | LunarWeb has the ability to run shell commands via PowerShell.<sup>\[194\]</sup> | 
| S1060 | Mafalda | Mafalda can execute PowerShell commands on a compromised machine.<sup>\[195\]</sup> | 
| G0059 | Magic Hound | Magic Hound has used PowerShell for execution and privilege escalation.<sup>\[196\]</sup><sup>\[197\]</sup><sup>\[198\]</sup><sup>\[199\]</sup><sup>\[200\]</sup> | 
| G1051 | Medusa Group | Medusa Group has leveraged PowerShell for execution and defense evasion.<sup>\[201\]</sup><sup>\[202\]</sup><sup>\[203\]</sup> Medusa Group has also utilized PowerShell to execute a bitsadmin transfer from file hosting site.<sup>\[204\]</sup> | 
| S1244 | Medusa Ransomware | Medusa Ransomware has launched PowerShell scripts for execution and defense evasion.<sup>\[204\]</sup><sup>\[205\]</sup> | 
| G0045 | menuPass | menuPass uses PowerSploit to inject shellcode into PowerShell.<sup>\[206\]</sup><sup>\[207\]</sup> | 
| S0688 | Meteor | Meteor can use PowerShell commands to disable the network adapters on a victim machines.<sup>\[208\]</sup> | 
| S0553 | MoleNet | MoleNet can use PowerShell to set persistence.<sup>\[209\]</sup> | 
| G0021 | Molerats | Molerats used PowerShell implants on target machines.<sup>\[210\]</sup> | 
| S0256 | Mosquito | Mosquito can launch PowerShell Scripts.<sup>\[211\]</sup> | 
| G1019 | MoustachedBouncer | MoustachedBouncer has used plugins to execute PowerShell scripts.<sup>\[212\]</sup> | 
| S9032 | MuddyViper | MuddyViper has used PowerShell.exe to launch a reverse shell.<sup>\[189\]</sup> | 
| G0069 | MuddyWater | MuddyWater has used PowerShell for execution.<sup>\[213\]</sup><sup>\[214\]</sup><sup>\[215\]</sup><sup>\[216\]</sup><sup>\[217\]</sup><sup>\[218\]</sup><sup>\[219\]</sup><sup>\[220\]</sup><sup>\[221\]</sup><sup>\[222\]</sup><sup>\[174\]</sup> | 
| G0129 | Mustang Panda | Mustang Panda has used malicious PowerShell scripts to enable execution.<sup>\[223\]</sup><sup>\[224\]</sup><sup>\[225\]</sup> | 
| S0457 | Netwalker | Netwalker has been written in PowerShell and executed directly in memory, avoiding detection.<sup>\[226\]</sup><sup>\[227\]</sup> | 
| S0198 | NETWIRE | The NETWIRE binary has been executed via PowerShell script.<sup>\[228\]</sup> | 
| G1059 | NIMBUS MANTICORE | NIMBUS MANTICORE has leveraged PowerShell scripts to execute commands in the victim environment.<sup>\[229\]</sup> | 
| S0385 | njRAT | njRAT has executed PowerShell commands via auto-run registry key persistence.<sup>\[230\]</sup> | 
| G0133 | Nomadic Octopus | Nomadic Octopus has used PowerShell for execution.<sup>\[231\]</sup> | 
| G0049 | OilRig | OilRig has used PowerShell scripts for execution, including use of a macro to run a PowerShell command to decode file contents.<sup>\[55\]</sup><sup>\[232\]</sup><sup>\[233\]</sup><sup>\[234\]</sup> | 
| C0060 | Operation AkaiRyū | During Operation AkaiRyū, MirrorFace used PowerShell in execution chains to drop additional files such as embedded CAB files.<sup>\[235\]</sup><sup>\[236\]</sup> | 
| C0022 | Operation Dream Job | During Operation Dream Job, Lazarus Group used PowerShell commands to explore the environment of compromised victims.<sup>\[237\]</sup> | 
| C0014 | Operation Wocao | During Operation Wocao, threat actors used PowerShell on compromised systems.<sup>\[238\]</sup> | 
| S0352 | OSX\_OCEANLOTUS.D | OSX\_OCEANLOTUS.D uses PowerShell scripts.<sup>\[239\]</sup> | 
| G0040 | Patchwork | Patchwork used PowerSploit to download payloads, run a reverse shell, and execute malware on the victim's machine.<sup>\[240\]</sup><sup>\[241\]</sup> | 
| C0036 | Pikabot Distribution February 2024 | Pikabot Distribution February 2024 passed execution from obfuscated JavaScript files to PowerShell scripts to download and install Pikabot.<sup>\[242\]</sup> | 
| S0517 | Pillowmint | Pillowmint has used a PowerShell script to install a shim database.<sup>\[243\]</sup> | 
| G1040 | Play | Play has used Base64-encoded PowerShell scripts to disable Microsoft Defender.<sup>\[244\]</sup> | 
| G0033 | Poseidon Group | The Poseidon Group's Information Gathering Tool (IGT) includes PowerShell components.<sup>\[245\]</sup> | 
| S0150 | POSHSPY | POSHSPY uses PowerShell to execute various commands, one to execute its payload.<sup>\[246\]</sup> | 
| S1173 | PowerExchange | PowerExchange can use PowerShell to execute commands received from C2.<sup>\[247\]</sup> | 
| S1012 | PowerLess | PowerLess is written in and executed via PowerShell without using powershell.exe.<sup>\[248\]</sup> | 
| S0685 | PowerPunch | PowerPunch has the ability to execute through PowerShell.<sup>\[135\]</sup> | 
| S0441 | PowerShower | PowerShower is a backdoor written in PowerShell.<sup>\[156\]</sup> | 
| S0145 | POWERSOURCE | POWERSOURCE is a PowerShell backdoor.<sup>\[249\]</sup><sup>\[250\]</sup> | 
| S0194 | PowerSploit | PowerSploit modules are written in and executed via PowerShell.<sup>\[251\]</sup><sup>\[252\]</sup> | 
| S0393 | PowerStallion | PowerStallion uses PowerShell loops to iteratively check for available commands in its OneDrive C2 server.<sup>\[253\]</sup> | 
| S0223 | POWERSTATS | POWERSTATS uses PowerShell for obfuscation and execution.<sup>\[254\]</sup><sup>\[217\]</sup><sup>\[255\]</sup><sup>\[221\]</sup> | 
| S0371 | POWERTON | POWERTON is written in PowerShell.<sup>\[256\]</sup> | 
| S1046 | PowGoop | PowGoop has the ability to use PowerShell scripts to execute commands.<sup>\[221\]</sup> | 
| S0184 | POWRUNER | POWRUNER is written in PowerShell.<sup>\[55\]</sup> | 
| S1058 | Prestige | Prestige can use PowerShell for payload execution on targeted systems.<sup>\[257\]</sup> | 
| S0613 | PS1 | PS1 can utilize a PowerShell loader.<sup>\[258\]</sup> | 
| S0196 | PUNCHBUGGY | PUNCHBUGGY has used PowerShell scripts.<sup>\[259\]</sup> | 
| S0192 | Pupy | Pupy has a module for loading and executing PowerShell scripts.<sup>\[260\]</sup> | 
| S9019 | PureCrypter | PureCrypter can execute PowerShell commands to exclude files from EDR and to self-delete.<sup>\[261\]</sup><sup>\[262\]</sup> | 
| S1032 | PyDCrypt | PyDCrypt has attempted to execute with PowerShell.<sup>\[263\]</sup> | 
| S0583 | Pysa | Pysa has used Powershell scripts to deploy its ransomware.<sup>\[264\]</sup> | 
| S0650 | QakBot | QakBot can use PowerShell to download and execute payloads.<sup>\[265\]</sup> | 
| S1242 | Qilin | Qilin has been deployed on VMware vCenter and ESXi servers via custom PowerShell script.<sup>\[266\]</sup><sup>\[267\]</sup> Qilin has also used PowerShell for discovery in vCenter and Active Directory environments.<sup>\[268\]</sup> | 
| S0269 | QUADAGENT | QUADAGENT uses PowerShell scripts for execution.<sup>\[269\]</sup> | 
| S1212 | RansomHub | RansomHub can use PowerShell to delete volume shadow copies.<sup>\[270\]</sup> | 
| S0241 | RATANKBA | There is a variant of RATANKBA that uses a PowerShell script instead of the traditional PE form.<sup>\[271\]</sup><sup>\[272\]</sup> | 
| G1039 | RedCurl | RedCurl has used PowerShell to execute commands and to download malware.<sup>\[273\]</sup><sup>\[274\]</sup><sup>\[275\]</sup> | 
| C0047 | RedDelta Modified PlugX Infection Chain Operations | Mustang Panda used LNK files to execute PowerShell commands leading to eventual PlugX installation during RedDelta Modified PlugX Infection Chain Operations.<sup>\[276\]</sup> | 
| S0511 | RegDuke | RegDuke can extract and execute PowerShell scripts from C2 communications.<sup>\[113\]</sup> | 
| S0379 | Revenge RAT | Revenge RAT uses the PowerShell command `Reflection.Assembly` to load itself into memory to aid in execution.<sup>\[277\]</sup> | 
| S0496 | REvil | REvil has used PowerShell to delete volume shadow copies and download files.<sup>\[278\]</sup><sup>\[279\]</sup><sup>\[280\]</sup><sup>\[281\]</sup> | 
| S0270 | RogueRobin | RogueRobin uses a command prompt to run a PowerShell script from Excel.<sup>\[94\]</sup> To assist in establishing persistence, RogueRobin creates `%APPDATA%\OneDrive.bat` and saves the following string to it:`powershell.exe -WindowStyle Hidden -exec bypass -File "%APPDATA%\OneDrive.ps1"`.<sup>\[282\]</sup><sup>\[94\]</sup> | 
| G1031 | Saint Bear | Saint Bear relies extensively on PowerShell execution from malicious attachments and related content to retrieve and execute follow-on payloads.<sup>\[283\]</sup> | 
| S1018 | Saint Bot | Saint Bot has used PowerShell for execution.<sup>\[283\]</sup> | 
| G0034 | Sandworm Team | Sandworm Team has used PowerShell scripts to run a credential harvesting tool in memory to evade defenses.<sup>\[284\]</sup><sup>\[7\]</sup> | 
| S1085 | Sardonic | Sardonic has the ability to execute PowerShell commands on a compromised machine.<sup>\[285\]</sup> | 
| G1015 | Scattered Spider | Scattered Spider has used the PowerShell cmdlet Get-ADUser.<sup>\[286\]</sup> | 
| S0053 | SeaDuke | SeaDuke uses a module to execute Mimikatz with PowerShell to perform Pass the Ticket.<sup>\[22\]</sup> | 
| S0382 | ServHelper | ServHelper has the ability to execute a PowerShell script to get information from the infected host.<sup>\[287\]</sup> | 
| S9008 | Shai-Hulud | Shai-Hulud has utilized PowerShell `Invoke-WebRequest` to download and install the malicious payload.<sup>\[288\]</sup> | 
| C0058 | SharePoint ToolShell Exploitation | During SharePoint ToolShell Exploitation, threat actors used PowerShell to execute attacker-controlled encoded commands.<sup>\[289\]</sup><sup>\[290\]</sup><sup>\[291\]</sup><sup>\[292\]</sup> | 
| S0546 | SharpStage | SharpStage can execute arbitrary commands with PowerShell.<sup>\[209\]</sup><sup>\[293\]</sup> | 
| S0450 | SHARPSTATS | SHARPSTATS has the ability to employ a custom PowerShell script.<sup>\[255\]</sup> | 
| S1178 | ShrinkLocker | ShrinkLocker uses PowerShell to disable protectors used to secure the BitLocker encryption key on victim machines and then delete the key from the system.<sup>\[294\]</sup> | 
| G0121 | Sidewinder | Sidewinder has used PowerShell to drop and execute malware loaders.<sup>\[295\]</sup> | 
| G0091 | Silence | Silence has used PowerShell to download and execute payloads.<sup>\[296\]</sup><sup>\[297\]</sup> | 
| S0692 | SILENTTRINITY | SILENTTRINITY can use PowerShell to execute commands.<sup>\[298\]</sup> | 
| S0633 | Sliver | Sliver has built-in functionality to launch a Powershell command prompt.<sup>\[299\]</sup> | 
| S0649 | SMOKEDHAM | SMOKEDHAM can execute Powershell commands sent from its C2 server.<sup>\[300\]</sup> | 
| S1086 | Snip3 | Snip3 can use a PowerShell script for second-stage execution.<sup>\[301\]</sup><sup>\[302\]</sup> | 
| S0273 | Socksbot | Socksbot can write and execute PowerShell scripts.<sup>\[241\]</sup> | 
| C0024 | SolarWinds Compromise | During the SolarWinds Compromise, APT29 used PowerShell to create new tasks on remote machines, identify configuration settings, exfiltrate data, and execute other commands.<sup>\[303\]</sup><sup>\[304\]</sup><sup>\[305\]</sup> | 
| S1140 | Spica | Spica can use an obfuscated PowerShell command to create a scheduled task for persistence.<sup>\[306\]</sup> | 
| S0390 | SQLRat | SQLRat has used PowerShell to create a Meterpreter session.<sup>\[307\]</sup> | 
| S1030 | Squirrelwaffle | Squirrelwaffle has used PowerShell to execute its payload.<sup>\[308\]</sup><sup>\[309\]</sup> | 
| G0038 | Stealth Falcon | Stealth Falcon malware uses PowerShell commands to perform various functions, including gathering system information via WMI and executing commands from its C2 server.<sup>\[310\]</sup> | 
| G1053 | Storm-0501 | Storm-0501 has leveraged PowerShell to execute commands and scripts.<sup>\[311\]</sup><sup>\[312\]</sup> | 
| G1046 | Storm-1811 | Storm-1811 has used PowerShell for multiple purposes, such as using PowerShell scripts executing in an infinite loop to create an SSH connection to a command and control server.<sup>\[313\]</sup> | 
| S1183 | StrelaStealer | StrelaStealer variants have used PowerShell scripts to download or drop payloads, including obfuscated variants to connect to a WebDAV server to download and executed an encrypted DLL for installation.<sup>\[314\]</sup> | 
| S0491 | StrongPity | StrongPity can use PowerShell to add files to the Windows Defender exclusions list.<sup>\[315\]</sup> | 
| S9001 | SystemBC | SystemBC has used hidden scheduled tasks to execute PowerShell commands by adding the following: `-WindowStyle Hidden -ep bypass -file`.<sup>\[316\]</sup> | 
| G1018 | TA2541 | TA2541 has used PowerShell to download files and to inject into various Windows processes.<sup>\[317\]</sup> | 
| G0062 | TA459 | TA459 has used PowerShell for execution of a payload.<sup>\[318\]</sup> | 
| G0092 | TA505 | TA505 has used PowerShell to download and execute malware and reconnaissance scripts.<sup>\[319\]</sup><sup>\[320\]</sup><sup>\[321\]</sup><sup>\[322\]</sup> | 
| S1193 | TAMECAT | TAMECAT has used PowerShell to download and run additional content.<sup>\[323\]</sup> | 
| G0139 | TeamTNT | TeamTNT has executed PowerShell commands in batch scripts.<sup>\[324\]</sup> | 
| S9051 | The Gentlemen Ransomware | The Gentlemen Ransomware has utilized PowerShell to execute commands.<sup>\[325\]</sup><sup>\[326\]</sup><sup>\[327\]</sup><sup>\[328\]</sup> The Gentlemen Ransomware has also leveraged PowerShell cmdlets to disable real-time monitoring and set exclusions.<sup>\[327\]</sup> | 
| G0027 | Threat Group-3390 | Threat Group-3390 has used PowerShell for execution.<sup>\[329\]</sup><sup>\[69\]</sup> | 
| G0076 | Thrip | Thrip leveraged PowerShell to run commands to download payloads, traverse the compromised networks, and carry out reconnaissance.<sup>\[330\]</sup> | 
| G1022 | ToddyCat | ToddyCat has used Powershell scripts to perform post exploit collection.<sup>\[331\]</sup> | 
| G0131 | Tonto Team | Tonto Team has used PowerShell to download additional payloads.<sup>\[332\]</sup> | 
| S1201 | TRANSLATEXT | TRANSLATEXT has used PowerShell to collect system information and to upload the collected data to a Github repository.<sup>\[333\]</sup> | 
| S0266 | TrickBot | TrickBot has been known to use PowerShell to download new payloads, open documents, and upload data to command and control servers. <sup>\[334\]</sup> | 
| C0030 | Triton Safety Instrumented System Attack | In the Triton Safety Instrumented System Attack, TEMP.Veles used a publicly available PowerShell-based tool, WMImplant.<sup>\[335\]</sup> | 
| S1196 | Troll Stealer | Troll Stealer creates and executes a PowerShell script to delete itself.<sup>\[336\]</sup> | 
| S9034 | Tsundere Botnet | Tsundere Botnet has been distributed via a PowerShell script.<sup>\[337\]</sup><sup>\[338\]</sup> | 
| G0010 | Turla | Turla has used PowerShell to execute commands/scripts, in some cases via a custom executable or code from Empire's PSInject.<sup>\[339\]</sup><sup>\[253\]</sup><sup>\[340\]</sup> Turla has also used PowerShell scripts to load and execute malware in memory. | 
| G1048 | UNC3886 | UNC3886 has used a PowerShell script to search memory dumps for credentials.<sup>\[341\]</sup> | 
| S0386 | Ursnif | Ursnif droppers have used PowerShell in download cradles to download and execute the malware's full executable payload.<sup>\[342\]</sup> | 
| S0476 | Valak | Valak has used PowerShell to download additional modules.<sup>\[343\]</sup> | 
| S9050 | Vidar | Vidar has used PowerShell commands to modify Windows Defender’s list of excluded file extensions.<sup>\[344\]</sup> | 
| G1055 | VOID MANTICORE | VOID MANTICORE has utilized PowerShell to execute malware in victim environments.<sup>\[345\]</sup><sup>\[346\]</sup> | 
| G1017 | Volt Typhoon | Volt Typhoon has used PowerShell including for remote system discovery.<sup>\[347\]</sup><sup>\[348\]</sup><sup>\[349\]</sup> | 
| S0670 | WarzoneRAT | WarzoneRAT can use PowerShell to download files and execute commands.<sup>\[350\]</sup><sup>\[351\]</sup> | 
| S0514 | WellMess | WellMess can execute PowerShell scripts received from C2.<sup>\[352\]</sup><sup>\[353\]</sup> | 
| S0689 | WhisperGate | WhisperGate can use PowerShell to support multiple actions including execution and defense evasion.<sup>\[354\]</sup><sup>\[355\]</sup><sup>\[356\]</sup> | 
| G1035 | Winter Vivern | Winter Vivern passed execution from document macros to PowerShell scripts during initial access operations.<sup>\[357\]</sup> Winter Vivern used batch scripts that called PowerShell commands as part of initial access and installation operations.<sup>\[358\]</sup> | 
| G0090 | WIRTE | WIRTE has used PowerShell for script execution.<sup>\[359\]</sup> | 
| G0102 | Wizard Spider | Wizard Spider has used macros to execute PowerShell scripts to download malware on victim's machines.<sup>\[360\]</sup> It has also used PowerShell to execute commands and move laterally through a victim network.<sup>\[361\]</sup><sup>\[362\]</sup><sup>\[363\]</sup><sup>\[364\]</sup> | 
| S1065 | Woody RAT | Woody RAT can execute PowerShell commands and scripts with the use of .NET DLL, `WoodyPowerSession`.<sup>\[365\]</sup> | 
| S0341 | Xbash | Xbash can use scripts to invoke PowerShell to download a malicious PE executable or PE DLL for execution.<sup>\[366\]</sup> | 
| S1151 | ZeroCleare | ZeroCleare can use a malicious PowerShell script to bypass Windows controls.<sup>\[367\]</sup> | 
| S0330 | Zeus Panda | Zeus Panda uses PowerShell to download and execute the payload.<sup>\[368\]</sup> | 

| ID | Mitigation | Description | 
|---|---|---|
| M1049 | Antivirus/Antimalware | Anti-virus can be used to automatically quarantine suspicious files. | 
| M1045 | Code Signing | Set PowerShell execution policy to execute only signed scripts. | 
| M1042 | Disable or Remove Feature or Program | It may be possible to remove PowerShell from systems when not needed, but a review should be performed to assess the impact to an environment, since it could be in use for many legitimate purposes and administrative functions. Disable/restrict the WinRM Service to help prevent uses of PowerShell for remote execution. | 
| M1038 | Execution Prevention | Use application control where appropriate. PowerShell Constrained Language mode can be used to restrict access to sensitive or otherwise dangerous language elements such as those used to execute arbitrary Windows APIs or files (e.g., `Add-Type`).<sup>\[369\]</sup> | 
| M1026 | Privileged Account Management | When PowerShell is necessary, consider restricting PowerShell execution policy to administrators. Be aware that there are methods of bypassing the PowerShell execution policy, depending on environment configuration.<sup>\[370\]</sup> PowerShell JEA (Just Enough Administration) may also be used to sandbox administration and limit what commands admins/users can execute through remote PowerShell sessions.<sup>\[371\]</sup> | 

| ID | Name | Analytic ID | Analytic Description | 
|---|---|---|---|
| DET0455 | Abuse of PowerShell for Arbitrary Execution | AN1252 | Detects behavioral chains where PowerShell is launched with encoded commands, unusual parent processes, or suspicious modules loaded, potentially followed by network connections or child process spawning. Supports detection of both direct (powershell.exe) and indirect (.NET automation) invocations. |
