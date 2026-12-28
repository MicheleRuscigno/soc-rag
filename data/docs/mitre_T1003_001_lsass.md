SOURCE_URL: https://attack.mitre.org/techniques/T1003/001/

| ID | Name | 
|---|---|
| T1003.001 | LSASS Memory | 
| T1003.002 | Security Account Manager | 
| T1003.003 | NTDS | 
| T1003.004 | LSA Secrets | 
| T1003.005 | Cached Domain Credentials | 
| T1003.006 | DCSync | 
| T1003.007 | Proc Filesystem | 
| T1003.008 | /etc/passwd and /etc/shadow | 

Adversaries may attempt to access credential material stored in the process memory of the Local Security Authority Subsystem Service (LSASS). After a user logs on, the system generates and stores a variety of credential materials in LSASS process memory. These credential materials can be harvested by an administrative user or SYSTEM and used to conduct Lateral Movement using Use Alternate Authentication Material.

As well as in-memory techniques, the LSASS process memory can be dumped from the target host and analyzed on a local system.

For example, on the target host use procdump:

- `procdump -ma lsass.exe lsass_dump`

Locally, mimikatz can be run using:

- `sekurlsa::Minidump lsassdump.dmp`
- `sekurlsa::logonPasswords`

Built-in Windows tools such as `comsvcs.dll` can also be used:

Similar to Image File Execution Options Injection, the silent process exit mechanism can be abused to create a memory dump of `lsass.exe` through Windows Error Reporting (`WerFault.exe`).<sup>\[3\]</sup>

Windows Security Support Provider (SSP) DLLs are loaded into LSASS process at system start. Once loaded into the LSA, SSP DLLs have access to encrypted and plaintext passwords that are stored in Windows, such as any logged-on user's Domain password or smart card PINs. The SSP configuration is stored in two Registry keys: `HKLM\SYSTEM\CurrentControlSet\Control\Lsa\Security Packages` and `HKLM\SYSTEM\CurrentControlSet\Control\Lsa\OSConfig\Security Packages`. An adversary may modify these Registry keys to add new SSPs, which will be loaded the next time the system boots, or when the AddSecurityPackage Windows API function is called.<sup>\[4\]</sup>

The following SSPs can be used to access credentials:

- Msv: Interactive logons, batch logons, and service logons are done through the MSV authentication package.
- Wdigest: The Digest Authentication protocol is designed for use with Hypertext Transfer Protocol (HTTP) and Simple Authentication Security Layer (SASL) exchanges.<sup>\[5\]</sup>
- Kerberos: Preferred for mutual client-server domain authentication in Windows 2000 and later.
- CredSSP:  Provides SSO and Network Level Authentication for Remote Desktop Services.<sup>\[5\]</sup>

| ID | Name | Description | 
|---|---|---|
| C0025 | 2016 Ukraine Electric Power Attack | During the 2016 Ukraine Electric Power Attack, Sandworm Team used Mimikatz to capture and use legitimate credentials.<sup>\[6\]</sup> | 
| C0063 | 2025 Poland Wiper Attacks | During the 2025 Poland Wiper Attacks, the adversaries attempted to dump credentials utilizing LSASS.<sup>\[7\]</sup><sup>\[8\]</sup> | 
| G1030 | Agrius | Agrius used tools such as Mimikatz to dump LSASS memory to capture credentials in victim environments.<sup>\[9\]</sup> | 
| G0006 | APT1 | APT1 has been known to use credential dumping using Mimikatz.<sup>\[10\]</sup> | 
| G0007 | APT28 | APT28 regularly deploys both publicly available (ex: Mimikatz) and custom password retrieval tools on victims.<sup>\[11\]</sup><sup>\[12\]</sup> They have also dumped the LSASS process memory using the MiniDump function.<sup>\[13\]</sup> | 
| G0022 | APT3 | APT3 has used a tool to dump credentials by injecting itself into lsass.exe and triggering with the argument "dig."<sup>\[14\]</sup> | 
| G0050 | APT32 | APT32 used Mimikatz and customized versions of Windows Credential Dumper to harvest credentials.<sup>\[15\]</sup><sup>\[16\]</sup> | 
| G0064 | APT33 | APT33 has used a variety of publicly available tools like LaZagne, Mimikatz, and ProcDump to dump credentials.<sup>\[17\]</sup><sup>\[18\]</sup> | 
| G0087 | APT39 | APT39 has used Mimikatz, Windows Credential Editor and ProcDump to dump credentials.<sup>\[19\]</sup> | 
| G0096 | APT41 | APT41 has used hashdump, Mimikatz, Procdump, and the Windows Credential Editor to dump password hashes from memory and authenticate to other user accounts.<sup>\[20\]</sup><sup>\[21\]</sup><sup>\[22\]</sup> | 
| G1023 | APT5 | APT5 has used the Task Manager process to target LSASS process memory in order to obtain NTLM password hashes. APT5 has also dumped clear text passwords and hashes from memory using Mimikatz hosted through an RDP mapped drive.<sup>\[23\]</sup> | 
| G0143 | Aquatic Panda | Aquatic Panda has attempted to harvest credentials through LSASS memory dumping.<sup>\[24\]</sup> | 
| S0606 | Bad Rabbit | Bad Rabbit has used Mimikatz to harvest credentials from the victim's machine.<sup>\[25\]</sup> | 
| G0108 | Blue Mockingbird | Blue Mockingbird has used Mimikatz to retrieve credentials from LSASS memory.<sup>\[26\]</sup> | 
| G0060 | BRONZE BUTLER | BRONZE BUTLER has used various tools (such as Mimikatz and WCE) to perform credential dumping.<sup>\[27\]</sup> | 
| C0032 | C0032 | During the C0032 campaign, TEMP.Veles used Mimikatz and a custom tool, SecHack, to harvest credentials.<sup>\[28\]</sup> | 
| G0003 | Cleaver | Cleaver has been known to dump credentials using Mimikatz and Windows Credential Editor.<sup>\[29\]</sup> | 
| S0154 | Cobalt Strike | Cobalt Strike can spawn a job to inject into LSASS memory and dump password hashes.<sup>\[30\]</sup> | 
| S0046 | CozyCar | CozyCar has executed Mimikatz to harvest stored credentials from the victim and further victim penetration.<sup>\[31\]</sup> | 
| C0029 | Cutting Edge | During Cutting Edge, threat actors used Task Manager to dump LSASS memory from Windows devices to disk.<sup>\[32\]</sup> | 
| S0187 | Daserf | Daserf leverages Mimikatz and Windows Credential Editor to steal credentials.<sup>\[33\]</sup> | 
| G1006 | Earth Lusca | Earth Lusca has used ProcDump to obtain the hashes of credentials by dumping the memory of the LSASS process.<sup>\[34\]</sup> | 
| G1003 | Ember Bear | Ember Bear uses legitimate Sysinternals tools such as procdump to dump LSASS memory.<sup>\[35\]</sup><sup>\[36\]</sup> | 
| S0367 | Emotet | Emotet has been observed dropping and executing password grabber modules including Mimikatz.<sup>\[37\]</sup><sup>\[38\]</sup> | 
| S0363 | Empire | Empire contains an implementation of Mimikatz to gather credentials from memory.<sup>\[39\]</sup> | 
| G1016 | FIN13 | FIN13 has obtained memory dumps with ProcDump to parse and extract credentials from a victim's LSASS process memory with Mimikatz.<sup>\[40\]</sup><sup>\[41\]</sup> | 
| G0037 | FIN6 | FIN6 has used Windows Credential Editor for credential dumping.<sup>\[42\]</sup><sup>\[43\]</sup> | 
| G0061 | FIN8 | FIN8 harvests credentials using Invoke-Mimikatz or Windows Credentials Editor (WCE).<sup>\[44\]</sup> | 
| G0117 | Fox Kitten | Fox Kitten has used prodump to dump credentials from LSASS.<sup>\[45\]</sup> | 
| G0093 | GALLIUM | GALLIUM used a modified version of Mimikatz along with a PowerShell-based Mimikatz to dump credentials on the victim machines.<sup>\[46\]</sup><sup>\[47\]</sup> | 
| S0342 | GreyEnergy | GreyEnergy has a module for Mimikatz to collect Windows credentials from the victim’s machine.<sup>\[48\]</sup> | 
| G0125 | HAFNIUM | HAFNIUM has used `procdump` to dump the LSASS process memory.<sup>\[49\]</sup><sup>\[1\]</sup><sup>\[50\]</sup> | 
| C0038 | HomeLand Justice | During HomeLand Justice, threat actors dumped LSASS memory on compromised hosts.<sup>\[51\]</sup> | 
| S0357 | Impacket | SecretsDump and Mimikatz modules within Impacket can perform credential dumping to obtain account and password information.<sup>\[52\]</sup> | 
| G0119 | Indrik Spider | Indrik Spider used Cobalt Strike to carry out credential dumping using ProcDump.<sup>\[53\]</sup> | 
| G0004 | Ke3chang | Ke3chang has dumped credentials, including by using Mimikatz.<sup>\[54\]</sup><sup>\[55\]</sup><sup>\[56\]</sup> | 
| G0094 | Kimsuky | Kimsuky has gathered credentials using Mimikatz and ProcDump.<sup>\[57\]</sup><sup>\[58\]</sup><sup>\[59\]</sup> | 
| S0349 | LaZagne | LaZagne can perform credential dumping from memory to obtain account and password information.<sup>\[60\]</sup> | 
| G0077 | Leafminer | Leafminer used several tools for retrieving login and password information, including LaZagne and Mimikatz.<sup>\[61\]</sup> | 
| G0065 | Leviathan | Leviathan has used publicly available tools to dump password hashes, including ProcDump and WCE.<sup>\[62\]</sup> | 
| S0681 | Lizar | Lizar can run Mimikatz to harvest credentials.<sup>\[63\]</sup><sup>\[64\]</sup> | 
| S0121 | Lslsass | Lslsass can dump active logon session password hashes from the lsass process.<sup>\[10\]</sup> | 
| S1060 | Mafalda | Mafalda can dump password hashes from `LSASS.exe`.<sup>\[65\]</sup> | 
| G0059 | Magic Hound | Magic Hound has stolen domain credentials by dumping LSASS process memory using Task Manager, comsvcs.dll, and from a Microsoft Active Directory Domain Controller using Mimikatz.<sup>\[66\]</sup><sup>\[67\]</sup><sup>\[68\]</sup><sup>\[69\]</sup> | 
| G1051 | Medusa Group | Medusa Group has leveraged Mimikatz to dump LSASS to harvest credentials.<sup>\[70\]</sup> | 
| S0002 | Mimikatz | Mimikatz performs credential dumping to obtain account and password information useful in gaining access to additional systems and enterprise network resources. It contains functionality to acquire information about credentials in many ways, including from the LSASS Memory.<sup>\[71\]</sup><sup>\[72\]</sup><sup>\[73\]</sup><sup>\[74\]</sup> | 
| G1054 | MirrorFace | MirrorFace has dumped LSASS memory for credential access.<sup>\[75\]</sup> | 
| G1036 | Moonstone Sleet | Moonstone Sleet retrieved credentials from LSASS memory.<sup>\[76\]</sup> | 
| G0069 | MuddyWater | MuddyWater has performed credential dumping with Mimikatz and procdump64.exe.<sup>\[77\]</sup><sup>\[78\]</sup><sup>\[79\]</sup> | 
| G0129 | Mustang Panda | Mustang Panda has harvested credentials from memory of lssas.exe with Mimikatz.<sup>\[80\]</sup> | 
| S0056 | Net Crawler | Net Crawler uses credential dumpers such as Mimikatz and Windows Credential Editor to extract cached credentials from Windows systems.<sup>\[29\]</sup> | 
| S0368 | NotPetya | NotPetya contains a modified version of Mimikatz to help gather credentials that are later used for lateral movement.<sup>\[81\]</sup><sup>\[82\]</sup><sup>\[74\]</sup> | 
| G0049 | OilRig | OilRig has used credential dumping tools such as Mimikatz to steal credentials to accounts logged into the compromised system and to Outlook Web Access.<sup>\[83\]</sup><sup>\[84\]</sup><sup>\[66\]</sup><sup>\[85\]</sup> | 
| S0439 | Okrum | Okrum was seen using MimikatzLite to perform credential dumping.<sup>\[86\]</sup> | 
| S0365 | Olympic Destroyer | Olympic Destroyer contains a module that tries to obtain credentials from LSASS, similar to Mimikatz. These credentials are used with PsExec and Windows Management Instrumentation to help the malware propagate itself across a network.<sup>\[87\]</sup> | 
| C0061 | Operation Digital Eye | During Operation Digital Eye, threat actors targeted memory from the LSASS process to extract credentials.<sup>\[88\]</sup> | 
| C0014 | Operation Wocao | During Operation Wocao, threat actors used ProcDump to dump credentials from memory.<sup>\[89\]</sup> | 
| G0068 | PLATINUM | PLATINUM has used keyloggers that are also capable of dumping credentials.<sup>\[90\]</sup> | 
| G1040 | Play | Play has used Mimikatz and the Windows Task Manager to dump LSASS process memory.<sup>\[91\]</sup> | 
| S0428 | PoetRAT | PoetRAT used voStro.exe, a compiled pypykatz (Python version of Mimikatz), to steal credentials.<sup>\[92\]</sup> | 
| S0378 | PoshC2 | PoshC2 contains an implementation of Mimikatz to gather credentials from memory.<sup>\[93\]</sup> | 
| S0194 | PowerSploit | PowerSploit contains a collection of Exfiltration modules that can harvest credentials using Mimikatz.<sup>\[94\]</sup><sup>\[95\]</sup> | 
| S0192 | Pupy | Pupy can execute Lazagne as well as Mimikatz using PowerShell.<sup>\[96\]</sup> | 
| S0583 | Pysa | Pysa can perform OS credential dumping using Mimikatz.<sup>\[97\]</sup> | 
| S1242 | Qilin | Qilin can employ an embedded Mimikatz module to dump LSASS memory.<sup>\[98\]</sup> | 
| G1039 | RedCurl | RedCurl used LaZagne to obtain passwords from memory.<sup>\[99\]</sup><sup>\[100\]</sup> | 
| G0034 | Sandworm Team | Sandworm Team has used its plainpwd tool, a modified version of Mimikatz, and comsvcs.dll to dump Windows credentials from system memory.<sup>\[101\]</sup><sup>\[102\]</sup><sup>\[103\]</sup> | 
| C0058 | SharePoint ToolShell Exploitation | During SharePoint ToolShell Exploitation, threat actors used Mimikatz to dump LSASS memory.<sup>\[104\]</sup> | 
| G0091 | Silence | Silence has used the Farse6.1 utility (based on Mimikatz) to extract credentials from lsass.exe.<sup>\[105\]</sup> | 
| S0692 | SILENTTRINITY | SILENTTRINITY can create a memory dump of LSASS via the `MiniDumpWriteDump Win32` API call.<sup>\[106\]</sup> | 
| S0633 | Sliver | Sliver has a built-in `procdump` command allowing for retrieval of memory from processes such as `lsass.exe` for credential harvesting.<sup>\[107\]</sup> | 
| G0027 | Threat Group-3390 | Threat Group-3390 actors have used a modified version of Mimikatz called Wrapikatz to dump credentials. They have also dumped credentials from domain controllers.<sup>\[108\]</sup><sup>\[109\]</sup> | 
| C0030 | Triton Safety Instrumented System Attack | In the Triton Safety Instrumented System Attack, TEMP.Veles used Mimikatz.<sup>\[110\]</sup> | 
| G1048 | UNC3886 | UNC3886 has used MiniDump to dump process memory and search for cleartext credentials.<sup>\[111\]</sup> | 
| G1055 | VOID MANTICORE | VOID MANTICORE has dumped LSASS credentials using `comsvcs.dll` via `rundll32.exe`.<sup>\[112\]</sup> | 
| G1017 | Volt Typhoon | Volt Typhoon has attempted to access hashed credentials from the LSASS process memory space.<sup>\[113\]</sup><sup>\[114\]</sup> | 
| G0107 | Whitefly | Whitefly has used Mimikatz to obtain credentials.<sup>\[115\]</sup> | 
| S0005 | Windows Credential Editor | Windows Credential Editor can dump credentials.<sup>\[116\]</sup> | 
| G0102 | Wizard Spider | Wizard Spider has dumped the lsass.exe memory to harvest credentials with the use of open-source tool LaZagne.<sup>\[117\]</sup> | 

| ID | Mitigation | Description | 
|---|---|---|
| M1040 | Behavior Prevention on Endpoint | On Windows 10, enable Attack Surface Reduction (ASR) rules to secure LSASS and prevent credential stealing. <sup>\[118\]</sup> | 
| M1043 | Credential Access Protection | With Windows 10, Microsoft implemented new protections called Credential Guard to protect the LSA secrets that can be used to obtain credentials through forms of credential dumping. It is not configured by default and has hardware and firmware system requirements. It also does not protect against all forms of credential dumping.<sup>\[119\]</sup><sup>\[120\]</sup> | 
| M1028 | Operating System Configuration | Consider disabling or restricting NTLM.<sup>\[121\]</sup> Consider disabling WDigest authentication.<sup>\[122\]</sup> | 
| M1027 | Password Policies | Ensure that local administrator accounts have complex, unique passwords across all systems on the network. | 
| M1026 | Privileged Account Management | Do not put user or admin domain accounts in the local administrator groups across systems unless they are tightly controlled, as this is often equivalent to having a local administrator account with the same password on all systems. Follow best practices for design and administration of an enterprise network to limit privileged account use across administrative tiers. | 
| M1025 | Privileged Process Integrity | On Windows 8.1 and Windows Server 2012 R2, enable Protected Process Light for LSA.<sup>\[123\]</sup> | 
| M1017 | User Training | Limit credential overlap across accounts and systems by training users and administrators not to use the same password for multiple accounts. | 

| ID | Name | Analytic ID | Analytic Description | 
|---|---|---|---|
| DET0363 | Detection of Credential Dumping from LSASS Memory via Access and Dump Sequence | AN1030 | A non-privileged or abnormal process attempts to open a handle with full access (0x1F0FFF) to lsass.exe and subsequently invokes memory dump, file creation, or registry modification indicative of credential scraping. This behavior chain reflects staged credential theft activity. |
