SOURCE_URL: https://attack.mitre.org/techniques/T1566/001/

| ID | Name | 
|---|---|
| T1566.001 | Spearphishing Attachment | 
| T1566.002 | Spearphishing Link | 
| T1566.003 | Spearphishing via Service | 
| T1566.004 | Spearphishing Voice | 

Adversaries may send spearphishing emails with a malicious attachment in an attempt to gain access to victim systems. Spearphishing attachment is a specific variant of spearphishing. Spearphishing attachment is different from other forms of spearphishing in that it employs the use of malware attached to an email. All forms of spearphishing are electronically delivered social engineering targeted at a specific individual, company, or industry. In this scenario, adversaries attach a file to the spearphishing email and usually rely upon User Execution to gain execution.<sup>\[1\]</sup> Spearphishing may also involve social engineering techniques, such as posing as a trusted source.

There are many options for the attachment such as Microsoft Office documents, executables, PDFs, or archived files. Upon opening the attachment (and potentially clicking past protections), the adversary's payload exploits a vulnerability or directly executes on the user's system. The text of the spearphishing email usually tries to give a plausible reason why the file should be opened, and may explain how to bypass system protections in order to do so. The email may also contain instructions on how to decrypt an attachment, such as a zip file password, in order to evade email boundary defenses. Adversaries frequently manipulate file extensions and icons in order to make attached executables appear to be document files, or files exploiting one application appear to be a file for a different one.

| ID | Name | Description | 
|---|---|---|
| C0028 | 2015 Ukraine Electric Power Attack | During the 2015 Ukraine Electric Power Attack, Sandworm Team obtained their initial foothold into many IT systems using Microsoft Office attachments delivered through phishing emails. <sup>\[2\]</sup> | 
| G0018 | admin@338 | admin@338 has sent emails with malicious Microsoft Office documents attached.<sup>\[3\]</sup> | 
| S0331 | Agent Tesla | The primary delivered mechanism for Agent Tesla is through email phishing messages.<sup>\[4\]</sup> | 
| G0130 | Ajax Security Team | Ajax Security Team has used personalized spearphishing attachments.<sup>\[5\]</sup> | 
| G0138 | Andariel | Andariel has conducted spearphishing campaigns that included malicious Word or Excel attachments.<sup>\[6\]</sup><sup>\[7\]</sup> | 
| S0622 | AppleSeed | AppleSeed has been distributed to victims through malicious e-mail attachments.<sup>\[8\]</sup> | 
| G0099 | APT-C-36 | APT-C-36 has used spearphishing emails with malicious .pdf and .docx files and password protected RAR attachments to avoid being detected by the email gateway.<sup>\[9\]</sup><sup>\[10\]</sup><sup>\[11\]</sup><sup>\[11\]</sup> | 
| G0006 | APT1 | APT1 has sent spearphishing emails containing malicious attachments.<sup>\[12\]</sup> | 
| G0005 | APT12 | APT12 has sent emails with malicious Microsoft Office documents and PDFs attached.<sup>\[13\]</sup><sup>\[14\]</sup> | 
| G0073 | APT19 | APT19 sent spearphishing emails with malicious attachments in RTF and XLSM formats to deliver initial exploits.<sup>\[15\]</sup> | 
| G0007 | APT28 | APT28 sent spearphishing emails containing malicious Microsoft Office and RAR attachments.<sup>\[16\]</sup><sup>\[17\]</sup><sup>\[18\]</sup><sup>\[19\]</sup><sup>\[20\]</sup><sup>\[21\]</sup><sup>\[22\]</sup><sup>\[23\]</sup><sup>\[24\]</sup> | 
| G0016 | APT29 | APT29 has used spearphishing emails with an attachment to deliver files with exploits to initial victims.<sup>\[25\]</sup><sup>\[26\]</sup><sup>\[27\]</sup><sup>\[28\]</sup> | 
| G0013 | APT30 | APT30 has used spearphishing emails with malicious DOC attachments.<sup>\[29\]</sup> | 
| G0050 | APT32 | APT32 has sent spearphishing emails with a malicious executable disguised as a document or spreadsheet.<sup>\[30\]</sup><sup>\[31\]</sup><sup>\[32\]</sup><sup>\[33\]</sup><sup>\[34\]</sup><sup>\[35\]</sup> | 
| G0064 | APT33 | APT33 has sent spearphishing e-mails with archive attachments.<sup>\[36\]</sup> | 
| G0067 | APT37 | APT37 delivers malware using spearphishing emails with malicious HWP attachments.<sup>\[37\]</sup><sup>\[38\]</sup><sup>\[39\]</sup> | 
| G0082 | APT38 | APT38 has conducted spearphishing campaigns using malicious email attachments.<sup>\[40\]</sup> APT38 has sent fake Zoom support emails with malicious attachments.<sup>\[41\]</sup> | 
| G0087 | APT39 | APT39 leveraged spearphishing emails with malicious attachments to initially compromise victims.<sup>\[42\]</sup><sup>\[43\]</sup><sup>\[44\]</sup> | 
| G0096 | APT41 | APT41 sent spearphishing emails with attachments such as compiled HTML (.chm) files to initially compromise their victims.<sup>\[45\]</sup> | 
| S0373 | Astaroth | Astaroth has been delivered via malicious e-mail attachments.<sup>\[46\]</sup> | 
| S1087 | AsyncRAT | AsyncRAT has been delivered via malicious email attachments.<sup>\[11\]</sup> | 
| S0642 | BADFLICK | BADFLICK has been distributed via spearphishing campaigns containing malicious Microsoft Word documents.<sup>\[47\]</sup> | 
| S0234 | Bandook | Bandook is delivered via a malicious Word document inside a zip file.<sup>\[48\]</sup> | 
| S0268 | Bisonal | Bisonal has been delivered as malicious email attachments.<sup>\[49\]</sup> | 
| G1002 | BITTER | BITTER has sent spearphishing emails with a malicious RTF document or Excel spreadsheet.<sup>\[50\]</sup><sup>\[51\]</sup> | 
| G0098 | BlackTech | BlackTech has used spearphishing e-mails with malicious password-protected archived files (ZIP or RAR) to deliver malware.<sup>\[52\]</sup><sup>\[53\]</sup> | 
| S0520 | BLINDINGCAN | BLINDINGCAN has been delivered by phishing emails containing malicious Microsoft Office documents.<sup>\[54\]</sup> | 
| G0060 | BRONZE BUTLER | BRONZE BUTLER used spearphishing emails with malicious Microsoft Word attachments to infect victims.<sup>\[55\]</sup><sup>\[56\]</sup> | 
| S1039 | Bumblebee | Bumblebee has gained execution through luring users into opening malicious attachments.<sup>\[57\]</sup><sup>\[58\]</sup><sup>\[59\]</sup><sup>\[60\]</sup> | 
| C0011 | C0011 | During C0011, Transparent Tribe sent malicious attachments via email to student targets in India.<sup>\[61\]</sup> | 
| C0015 | C0015 | For C0015, security researchers assessed the threat actors likely used a phishing campaign to distribute a weaponized attachment to victims.<sup>\[62\]</sup> | 
| S0631 | Chaes | Chaes has been delivered by sending victims a phishing email containing a malicious .docx file.<sup>\[63\]</sup> | 
| S0660 | Clambling | Clambling has been delivered to victim's machines through malicious e-mail attachments.<sup>\[64\]</sup> | 
| G0080 | Cobalt Group | Cobalt Group has sent spearphishing emails with various attachment types to corporate and personal email accounts of victim organizations. Attachment types have included .rtf, .doc, .xls, archives containing LNK files, and password protected archives containing .exe and .scr executables.<sup>\[65\]</sup><sup>\[66\]</sup><sup>\[67\]</sup><sup>\[68\]</sup><sup>\[69\]</sup><sup>\[70\]</sup><sup>\[71\]</sup><sup>\[72\]</sup> | 
| G0142 | Confucius | Confucius has crafted and sent victims malicious attachments to gain initial access.<sup>\[73\]</sup> | 
| G1012 | CURIUM | CURIUM has used phishing with malicious attachments for initial access to victim environments.<sup>\[74\]</sup> | 
| S1014 | DanBot | DanBot has been distributed within a malicious Excel attachment via spearphishing emails.<sup>\[75\]</sup> | 
| S1111 | DarkGate | DarkGate can be distributed through emails with malicious attachments from a spoofed email address.<sup>\[76\]</sup> | 
| G0012 | Darkhotel | Darkhotel has sent spearphishing emails with malicious RAR and .LNK attachments.<sup>\[77\]</sup><sup>\[78\]</sup> | 
| G0079 | DarkHydrus | DarkHydrus has sent spearphishing emails with password-protected RAR archives containing malicious Excel Web Query files (.iqy). The group has also sent spearphishing emails that contained malicious Microsoft Office documents that use the "attachedTemplate" technique to load a template from a remote server.<sup>\[1\]</sup><sup>\[79\]</sup><sup>\[80\]</sup> | 
| S1066 | DarkTortilla | DarkTortilla has been distributed via spearphishing emails containing archive attachments, with file types such as .iso, .zip, .img, .dmg, and .tar, as well as through malicious documents.<sup>\[81\]</sup> | 
| S0673 | DarkWatchman | DarkWatchman has been delivered via spearphishing emails that contain a malicious zip file.<sup>\[82\]</sup> | 
| G0035 | Dragonfly | Dragonfly has sent emails with malicious attachments to gain initial access.<sup>\[83\]</sup> | 
| G0066 | Elderwood | Elderwood has delivered zero-day exploits and malware to victims via targeted emails containing malicious attachments.<sup>\[84\]</sup><sup>\[85\]</sup> | 
| S0367 | Emotet | Emotet has been delivered by phishing emails containing attachments. <sup>\[86\]</sup><sup>\[87\]</sup><sup>\[88\]</sup><sup>\[89\]</sup><sup>\[90\]</sup><sup>\[91\]</sup><sup>\[92\]</sup><sup>\[93\]</sup><sup>\[94\]</sup> | 
| S0634 | EnvyScout | EnvyScout has been distributed via spearphishing as an email attachment.<sup>\[95\]</sup> | 
| G1011 | EXOTIC LILY | EXOTIC LILY conducted an e-mail thread-hijacking campaign with malicious ISO attachments.<sup>\[96\]</sup><sup>\[57\]</sup> | 
| G0137 | Ferocious Kitten | Ferocious Kitten has conducted spearphishing campaigns containing malicious documents to lure victims to open the attachments.<sup>\[97\]</sup> | 
| G0085 | FIN4 | FIN4 has used spearphishing emails containing attachments (which are often stolen, legitimate documents sent from compromised accounts) with embedded malicious macros.<sup>\[98\]</sup><sup>\[99\]</sup> | 
| G0037 | FIN6 | FIN6 has targeted victims with e-mails containing malicious attachments.<sup>\[100\]</sup> | 
| G0046 | FIN7 | FIN7 sent spearphishing emails with either malicious Microsoft Documents or RTF files attached.<sup>\[101\]</sup><sup>\[102\]</sup><sup>\[103\]</sup><sup>\[104\]</sup><sup>\[105\]</sup> | 
| G0061 | FIN8 | FIN8 has distributed targeted emails containing Word documents with embedded malicious macros.<sup>\[106\]</sup><sup>\[107\]</sup><sup>\[108\]</sup> | 
| S0696 | Flagpro | Flagpro has been distributed via spearphishing as an email attachment.<sup>\[53\]</sup> | 
| C0001 | Frankenstein | During Frankenstein, the threat actors likely used spearphishing emails to send malicious Microsoft Word documents.<sup>\[109\]</sup> | 
| G0084 | Gallmaker | Gallmaker sent emails with malicious Microsoft Office documents attached.<sup>\[110\]</sup> | 
| G0047 | Gamaredon Group | Gamaredon Group has delivered spearphishing emails with malicious attachments to targets.<sup>\[111\]</sup><sup>\[112\]</sup><sup>\[113\]</sup><sup>\[114\]</sup><sup>\[115\]</sup><sup>\[116\]</sup><sup>\[117\]</sup><sup>\[118\]</sup><sup>\[119\]</sup> Additionally, Gamaredon Group has distributed malicious LNK files compressed in ZIP archives.<sup>\[120\]</sup> | 
| G0078 | Gorgon Group | Gorgon Group sent emails to victims with malicious Microsoft Office documents attached.<sup>\[121\]</sup> | 
| S0499 | Hancitor | Hancitor has been delivered via phishing emails with malicious attachments.<sup>\[122\]</sup> | 
| G0126 | Higaisa | Higaisa has sent spearphishing emails containing malicious attachments.<sup>\[123\]</sup><sup>\[124\]</sup> | 
| S0483 | IcedID | IcedID has been delivered via phishing e-mails with malicious attachments.<sup>\[125\]</sup><sup>\[126\]</sup> | 
| G0100 | Inception | Inception has used weaponized documents attached to spearphishing emails for reconnaissance and initial compromise.<sup>\[127\]</sup><sup>\[128\]</sup><sup>\[129\]</sup><sup>\[130\]</sup> | 
| G0136 | IndigoZebra | IndigoZebra sent spearphishing emails containing malicious password-protected RAR attachments.<sup>\[131\]</sup><sup>\[132\]</sup> | 
| S0528 | Javali | Javali has been delivered as malicious e-mail attachments.<sup>\[46\]</sup> | 
| S0648 | JSS Loader | JSS Loader has been delivered by phishing emails containing malicious Microsoft Excel attachments.<sup>\[104\]</sup> | 
| S9044 | Kali365 | Kali365 has delivered phishing emails with malicious PDF, Word, Excel, and PowerPoint attachments that direct victims to actor-controlled landing pages. <sup>\[133\]</sup> | 
| S0585 | Kerrdown | Kerrdown has been distributed through malicious e-mail attachments.<sup>\[35\]</sup> | 
| G0094 | Kimsuky | Kimsuky has used emails containing Word, Excel and/or HWP (Hangul Word Processor) documents in their spearphishing campaigns.<sup>\[134\]</sup><sup>\[135\]</sup><sup>\[136\]</sup><sup>\[137\]</sup><sup>\[138\]</sup><sup>\[8\]</sup><sup>\[139\]</sup><sup>\[140\]</sup> Kimsuky has also distributed emails with attached compressed zip files that contained malicious .LNK files masquerading as legitimate files.<sup>\[141\]</sup> Kimsuky has delivered tailored PDF documents that contain malicious links.<sup>\[142\]</sup> | 
| S0669 | KOCTOPUS | KOCTOPUS has been distributed via spearphishing emails with malicious attachments.<sup>\[143\]</sup> | 
| S0356 | KONNI | KONNI has been delivered via spearphishing campaigns through a malicious Word document.<sup>\[144\]</sup> | 
| S1075 | KOPILUWAK | KOPILUWAK has been delivered to victims as a malicious email attachment.<sup>\[145\]</sup> | 
| S9035 | LAMEHUG | LAMEHUG has been distributed through spearphishing emails with various AI-themed malicious attachments.<sup>\[146\]</sup> | 
| S1160 | Latrodectus | Latrodectus has been distributed through reply-chain phishing emails with malicious attachments.<sup>\[147\]</sup> | 
| G0032 | Lazarus Group | Lazarus Group has targeted victims with spearphishing emails containing malicious Microsoft Word documents.<sup>\[148\]</sup><sup>\[149\]</sup><sup>\[150\]</sup><sup>\[151\]</sup> | 
| G0140 | LazyScripter | LazyScripter has used spam emails weaponized with archive or document files as its initial infection vector.<sup>\[143\]</sup> | 
| G0065 | Leviathan | Leviathan has sent spearphishing emails with malicious attachments, including .rtf, .doc, and .xls files.<sup>\[152\]</sup><sup>\[153\]</sup> | 
| S9020 | LODEINFO | LODEINFO has been distributed to targeted victims via malicious email attachments.<sup>\[154\]</sup><sup>\[155\]</sup><sup>\[156\]</sup> | 
| S0447 | Lokibot | Lokibot is delivered via a malicious XLS attachment contained within a spearhpishing email.<sup>\[157\]</sup> | 
| S1213 | Lumma Stealer | Lumma Stealer  has been delivered through phishing emails with malicious attachments.<sup>\[158\]</sup> | 
| G0095 | Machete | Machete has delivered spearphishing emails that contain a zipped file with malicious contents.<sup>\[159\]</sup><sup>\[160\]</sup><sup>\[161\]</sup> | 
| G1026 | Malteiro | Malteiro has sent spearphishing emails containing malicious .zip files.<sup>\[162\]</sup> | 
| G0045 | menuPass | menuPass has sent malicious Office documents via email as part of spearphishing campaigns as well as executables disguised as documents.<sup>\[163\]</sup><sup>\[164\]</sup><sup>\[165\]</sup><sup>\[166\]</sup> | 
| S0455 | Metamorfo | Metamorfo has been delivered to victims via emails with malicious HTML attachments.<sup>\[167\]</sup><sup>\[168\]</sup> | 
| G1054 | MirrorFace | MirrorFace has sent spearphishing emails with malicious attachments to deliver malware payloads.<sup>\[154\]</sup><sup>\[155\]</sup><sup>\[156\]</sup> | 
| G0103 | Mofang | Mofang delivered spearphishing emails with malicious documents, PDFs, or Excel files attached.<sup>\[169\]</sup> | 
| G0021 | Molerats | Molerats has sent phishing emails with malicious Microsoft Word and PDF attachments.<sup>\[170\]</sup><sup>\[171\]</sup><sup>\[172\]</sup> | 
| G1036 | Moonstone Sleet | Moonstone Sleet delivered various payloads to victims as spearphishing attachments.<sup>\[173\]</sup> | 
| G0069 | MuddyWater | MuddyWater has compromised third parties and used compromised accounts to send spearphishing emails with targeted attachments to recipients.<sup>\[174\]</sup><sup>\[175\]</sup><sup>\[176\]</sup><sup>\[177\]</sup><sup>\[178\]</sup><sup>\[179\]</sup><sup>\[180\]</sup><sup>\[181\]</sup><sup>\[182\]</sup><sup>\[183\]</sup> MuddyWater has also sent spearphishing emails with the attachment Cybersecurity.doc, which served as the primarily payload for the next stage.<sup>\[184\]</sup> | 
| G0129 | Mustang Panda | Mustang Panda has used spearphishing attachments to deliver initial access payloads.<sup>\[185\]</sup><sup>\[186\]</sup><sup>\[187\]</sup><sup>\[188\]</sup><sup>\[189\]</sup><sup>\[190\]</sup><sup>\[191\]</sup><sup>\[192\]</sup><sup>\[193\]</sup> Mustang Panda has also delivered archive files such as RAR and ZIP files containing legitimate EXEs and malicious DLLs.<sup>\[187\]</sup><sup>\[188\]</sup><sup>\[189\]</sup> | 
| G0019 | Naikon | Naikon has used malicious e-mail attachments to deliver malware.<sup>\[194\]</sup> | 
| S0198 | NETWIRE | NETWIRE has been spread via e-mail campaigns utilizing malicious attachments.<sup>\[195\]</sup><sup>\[196\]</sup> | 
| G1059 | NIMBUS MANTICORE | NIMBUS MANTICORE has used spearphishing emails with malicious attachments to entice victims.<sup>\[197\]</sup> | 
| G0133 | Nomadic Octopus | Nomadic Octopus has targeted victims with spearphishing emails containing malicious attachments.<sup>\[198\]</sup><sup>\[199\]</sup> | 
| S0346 | OceanSalt | OceanSalt has been delivered via spearphishing emails with Microsoft Office attachments.<sup>\[200\]</sup> | 
| S0340 | Octopus | Octopus has been delivered via spearsphishing emails.<sup>\[199\]</sup> | 
| G0049 | OilRig | OilRig has sent spearphising emails with malicious attachments to potential victims using compromised and/or spoofed email accounts.<sup>\[201\]</sup><sup>\[202\]</sup><sup>\[203\]</sup><sup>\[204\]</sup> | 
| C0060 | Operation AkaiRyū | During Operation AkaiRyū, MirrorFace distributed crafted spearphishing emails containing malicious attachments.<sup>\[205\]</sup><sup>\[206\]</sup> | 
| C0022 | Operation Dream Job | During Operation Dream Job, Lazarus Group sent emails with malicious attachments to gain unauthorized access to targets' computers.<sup>\[207\]</sup><sup>\[208\]</sup> | 
| C0016 | Operation Dust Storm | During Operation Dust Storm, the threat actors sent spearphishing emails that contained a malicious Microsoft Word document.<sup>\[209\]</sup> | 
| C0005 | Operation Spalax | During Operation Spalax, the threat actors sent phishing emails that included a PDF document that in some cases led to the download and execution of malware.<sup>\[210\]</sup> | 
| S1017 | OutSteel | OutSteel has been distributed as a malicious attachment within a spearphishing email.<sup>\[211\]</sup> | 
| G0040 | Patchwork | Patchwork has used spearphishing with an attachment to deliver files with exploits to initial victims.<sup>\[212\]</sup><sup>\[213\]</sup><sup>\[214\]</sup><sup>\[215\]</sup> | 
| G0068 | PLATINUM | PLATINUM has sent spearphishing emails with attachments to victims as its primary initial access vector.<sup>\[216\]</sup> | 
| S0428 | PoetRAT | PoetRAT was distributed via malicious Word documents.<sup>\[217\]</sup> | 
| S0453 | Pony | Pony has been delivered via spearphishing attachments.<sup>\[218\]</sup> | 
| S0650 | QakBot | QakBot has spread through emails with malicious attachments.<sup>\[219\]</sup><sup>\[220\]</sup><sup>\[221\]</sup><sup>\[222\]</sup><sup>\[223\]</sup><sup>\[224\]</sup><sup>\[225\]</sup><sup>\[226\]</sup><sup>\[227\]</sup> | 
| S1242 | Qilin | Qilin has been delivered to victims through malicious email attachments.<sup>\[228\]</sup> | 
| S0458 | Ramsay | Ramsay has been distributed through spearphishing emails with malicious attachments.<sup>\[229\]</sup> | 
| G0075 | Rancor | Rancor has attached a malicious document to an email to gain initial access.<sup>\[230\]</sup> | 
| G1039 | RedCurl | RedCurl has used phishing emails with malicious files to gain initial access.<sup>\[231\]</sup><sup>\[232\]</sup> | 
| C0047 | RedDelta Modified PlugX Infection Chain Operations | Mustang Panda leveraged malicious attachments in spearphishing emails for initial access to victim environments in RedDelta Modified PlugX Infection Chain Operations.<sup>\[233\]</sup> | 
| S0332 | Remcos | Remcos has been spread through emails containing malicious documents.<sup>\[234\]</sup> | 
| S0496 | REvil | REvil has been distributed via malicious e-mail attachments including MS Word Documents.<sup>\[235\]</sup><sup>\[236\]</sup><sup>\[237\]</sup><sup>\[238\]</sup><sup>\[239\]</sup> | 
| S0433 | Rifdoor | Rifdoor has been distributed in e-mails with malicious Excel or Word documents.<sup>\[240\]</sup> | 
| S0240 | ROKRAT | ROKRAT has been delivered via spearphishing emails that contain a malicious Hangul Office or Microsoft Word document.<sup>\[241\]</sup> | 
| S0148 | RTM | RTM has been delivered via spearphishing attachments disguised as PDF documents.<sup>\[242\]</sup> | 
| G0048 | RTM | RTM has used spearphishing attachments to distribute its malware.<sup>\[243\]</sup> | 
| S9037 | RustyWater | RustyWater has sent spearphishing emails with the attachment Cybersecurity.doc, which served as the primary payload for the next stage.<sup>\[184\]</sup> | 
| G1031 | Saint Bear | Saint Bear uses a variety of file formats, such as Microsoft Office documents, ZIP archives, PDF documents, and other items as phishing attachments for initial access.<sup>\[211\]</sup> | 
| S1018 | Saint Bot | Saint Bot has been distributed as malicious attachments within spearphishing emails.<sup>\[244\]</sup><sup>\[211\]</sup> | 
| G0034 | Sandworm Team | Sandworm Team has delivered malicious Microsoft Office and ZIP file attachments via spearphishing emails.<sup>\[245\]</sup><sup>\[246\]</sup><sup>\[247\]</sup><sup>\[248\]</sup><sup>\[249\]</sup><sup>\[250\]</sup> | 
| G1008 | SideCopy | SideCopy has sent spearphishing emails with malicious hta file attachments.<sup>\[251\]</sup> | 
| G0121 | Sidewinder | Sidewinder has sent e-mails with malicious attachments often crafted for specific targets.<sup>\[252\]</sup> | 
| G0091 | Silence | Silence has sent emails with malicious DOCX, CHM, LNK and ZIP attachments. <sup>\[253\]</sup><sup>\[254\]</sup><sup>\[255\]</sup> | 
| S1086 | Snip3 | Snip3 has been delivered to victims through malicious e-mail attachments.<sup>\[256\]</sup> | 
| S1030 | Squirrelwaffle | Squirrelwaffle has been distributed via malicious Microsoft Office documents within spam emails.<sup>\[257\]</sup> | 
| G1033 | Star Blizzard | Star Blizzard has sent emails with malicious .pdf files to spread malware.<sup>\[258\]</sup> | 
| S1183 | StrelaStealer | StrelaStealer has been distributed as a spearphishing attachment.<sup>\[259\]</sup> | 
| S1064 | SVCReady | SVCReady has been distributed via spearphishing campaigns containing malicious Mircrosoft Word documents.<sup>\[260\]</sup> | 
| G1018 | TA2541 | TA2541 has sent phishing emails with malicious attachments for initial access including MS Word documents.<sup>\[261\]</sup><sup>\[262\]</sup> | 
| G0062 | TA459 | TA459 has targeted victims using spearphishing emails with malicious Microsoft Word attachments.<sup>\[263\]</sup> | 
| G0092 | TA505 | TA505 has used spearphishing emails with malicious attachments to initially compromise victims.<sup>\[264\]</sup><sup>\[265\]</sup><sup>\[266\]</sup><sup>\[267\]</sup><sup>\[268\]</sup><sup>\[269\]</sup><sup>\[270\]</sup><sup>\[271\]</sup><sup>\[272\]</sup> | 
| G0127 | TA551 | TA551 has sent spearphishing attachments with password protected ZIP files.<sup>\[273\]</sup><sup>\[274\]</sup><sup>\[275\]</sup> | 
| S0011 | Taidoor | Taidoor has been delivered through spearphishing emails.<sup>\[276\]</sup> | 
| G0089 | The White Company | The White Company has sent phishing emails with malicious Microsoft Word attachments to victims.<sup>\[277\]</sup> | 
| G0027 | Threat Group-3390 | Threat Group-3390 has used e-mail to deliver malicious attachments to victims.<sup>\[64\]</sup> | 
| S0665 | ThreatNeedle | ThreatNeedle has been distributed via a malicious Word document within a spearphishing email.<sup>\[149\]</sup> | 
| G0131 | Tonto Team | Tonto Team has delivered payloads via spearphishing attachments.<sup>\[278\]</sup> | 
| G0134 | Transparent Tribe | Transparent Tribe has sent spearphishing e-mails with attachments to deliver malicious payloads.<sup>\[279\]</sup><sup>\[280\]</sup><sup>\[281\]</sup><sup>\[282\]</sup><sup>\[283\]</sup> | 
| S0266 | TrickBot | TrickBot has used an email with an Excel sheet containing a malicious macro to deploy the malware<sup>\[284\]</sup> | 
| G0081 | Tropic Trooper | Tropic Trooper sent spearphishing emails that contained malicious Microsoft Office and fake installer file attachments.<sup>\[285\]</sup><sup>\[286\]</sup><sup>\[287\]</sup><sup>\[288\]</sup><sup>\[289\]</sup> | 
| S0476 | Valak | Valak has been delivered via spearphishing e-mails with password protected ZIP files.<sup>\[273\]</sup> | 
| S9050 | Vidar | Vidar has been distributed through emails that include malicious attachments, such as an ISO file, often masquerading as legitimate software, such as Adobe Photoshop or Microsoft Teams.<sup>\[290\]</sup> | 
| S0670 | WarzoneRAT | WarzoneRAT has been distributed as a malicious attachment within an email.<sup>\[291\]</sup><sup>\[73\]</sup> | 
| C0037 | Water Curupira Pikabot Distribution | Water Curupira Pikabot Distribution attached password-protected ZIP archives to deliver Pikabot installers.<sup>\[292\]</sup> | 
| G0112 | Windshift | Windshift has sent spearphishing emails with attachment to harvest credentials and deliver malware.<sup>\[293\]</sup> | 
| G1035 | Winter Vivern | Winter Vivern leverages malicious attachments delivered via email for initial access activity.<sup>\[294\]</sup><sup>\[295\]</sup><sup>\[296\]</sup> | 
| G0090 | WIRTE | WIRTE has sent emails to intended victims with malicious MS Word and Excel attachments.<sup>\[297\]</sup> | 
| G0102 | Wizard Spider | Wizard Spider has used spearphishing attachments to deliver Microsoft documents containing macros or PDFs containing malicious links to download either Emotet, Bokbot, TrickBot, or Bazar.<sup>\[298\]</sup><sup>\[299\]</sup><sup>\[300\]</sup> | 
| S1065 | Woody RAT | Woody RAT has been delivered via malicious Word documents and archive files.<sup>\[301\]</sup> | 
| S1207 | XLoader | XLoader has been delivered as a phishing attachment, including PDFs with embedded links, Word and Excel files, and various archive files (ZIP, RAR, ACE, and ISOs) containing EXE payloads.<sup>\[302\]</sup><sup>\[303\]</sup> | 
| S1013 | ZxxZ | ZxxZ has been distributed via spearphishing emails, usually containing a malicious RTF or Excel attachment.<sup>\[50\]</sup> | 

| ID | Mitigation | Description | 
|---|---|---|
| M1049 | Antivirus/Antimalware | Anti-virus can also automatically quarantine suspicious files. | 
| M1047 | Audit | Enable auditing and monitoring for email attachments and file transfers to detect and investigate suspicious activity. Regularly review logs for anomalies related to attachments containing potentially malicious content, as well as any attempts to execute or interact with these files. This practice helps identify spearphishing attempts before they can lead to further compromise. | 
| M1031 | Network Intrusion Prevention | Network intrusion prevention systems and systems designed to scan and remove malicious email attachments can be used to block activity. | 
| M1021 | Restrict Web-Based Content | Block unknown or unused attachments by default that should not be transmitted over email as a best practice to prevent some vectors, such as .scr, .exe, .pif, .cpl, etc. Some email scanning devices can open and analyze compressed and encrypted formats, such as zip and rar that may be used to conceal malicious attachments. | 
| M1054 | Software Configuration | Use anti-spoofing and email authentication mechanisms to filter messages based on validity checks of the sender domain (using SPF) and integrity of messages (using DKIM). Enabling these mechanisms within an organization (through policies such as DMARC) may enable recipients (intra-org and cross domain) to perform similar message filtering and validation.<sup>\[304\]</sup><sup>\[305\]</sup> | 
| M1018 | User Account Management | Apply user account management principles to limit permissions for accounts interacting with email attachments, ensuring that only necessary accounts have the ability to open or execute files. Restricting account privileges reduces the potential impact of malicious attachments by preventing unauthorized execution or spread of malware within the environment. | 
| M1017 | User Training | Users can be trained to identify social engineering techniques and spearphishing emails. | 

| ID | Name | Analytic ID | Analytic Description | 
|---|---|---|---|
| DET0236 | Detection Strategy for Spearphishing Attachment across OS Platforms | AN0655 | Detection of spearphishing attachments by correlating suspicious email delivery with subsequent file creation and abnormal process execution (e.g., Office spawning PowerShell or CMD). Behavior chain includes inbound email metadata → attachment stored on disk → process execution → outbound network activity. | 
|  |  | AN0656 | Phishing attachments executed on Linux systems are detected by linking email logs to file creation in mail directories and subsequent suspicious process execution. Look for unexpected binaries or scripts spawned from user mail directories and anomalous outbound network activity. | 
|  |  | AN0657 | Phishing attachment detection on macOS through correlation of Mail app logs, file creation in user directories, and abnormal process execution (e.g., Preview.app or Mail.app spawning Terminal or scripting binaries). Network traffic after attachment interaction is also monitored. |
