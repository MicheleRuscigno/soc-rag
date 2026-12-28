SOURCE_URL: https://attack.mitre.org/techniques/T1110/

Adversaries may use brute force techniques to gain access to accounts when passwords are unknown or when password hashes are obtained.<sup>\[1\]</sup> Without knowledge of the password for an account or set of accounts, an adversary may systematically guess the password using a repetitive or iterative mechanism.<sup>\[2\]</sup> Brute forcing passwords can take place via interaction with a service that will check the validity of those credentials or offline against previously acquired credential data, such as password hashes.

Brute forcing credentials may take place at various points during a breach. For example, adversaries may attempt to brute force access to Valid Accounts within a victim environment leveraging knowledge gathered from other post-compromise behaviors such as OS Credential Dumping, Account Discovery, or Password Policy Discovery. Adversaries may also combine brute forcing activity with behaviors such as External Remote Services as part of Initial Access.

If an adversary guesses the correct password but fails to log in to a compromised account due to location-based conditional access policies, they may change their infrastructure until they match the victim’s location and therefore bypass those policies.<sup>\[3\]</sup>

| ID | Name | Description | 
|---|---|---|
| C0025 | 2016 Ukraine Electric Power Attack | During the 2016 Ukraine Electric Power Attack, Sandworm Team used a script to attempt RPC authentication against a number of hosts.<sup>\[2\]</sup> | 
| G1030 | Agrius | Agrius engaged in various brute forcing activities via SMB in victim environments.<sup>\[4\]</sup> | 
| C0064 | AI-Assisted Breach of Mexico's Government Infrastructure | During the AI-Assisted Breach of Mexico's Government Infrastructure, the adversary tasked Claude Code with attempting to brute force SSH connections to systems. <sup>\[5\]</sup> | 
| G0007 | APT28 | APT28 can perform brute force attacks to obtain credentials.<sup>\[6\]</sup><sup>\[1\]</sup><sup>\[7\]</sup> | 
| G0082 | APT38 | APT38 has used brute force techniques to attempt account access when passwords are unknown or when password hashes are unavailable.<sup>\[8\]</sup> | 
| G0087 | APT39 | APT39 has used Ncrack to reveal credentials.<sup>\[9\]</sup> | 
| G0096 | APT41 | APT41 performed password brute-force attacks on the local admin account.<sup>\[10\]</sup> | 
| S0572 | Caterpillar WebShell | Caterpillar WebShell has a module to perform brute force attacks on a system.<sup>\[11\]</sup> | 
| S0220 | Chaos | Chaos conducts brute force attacks against SSH services to gain initial access.<sup>\[12\]</sup> | 
| S0488 | CrackMapExec | CrackMapExec can brute force supplied user credentials across a network range.<sup>\[13\]</sup> | 
| G0105 | DarkVishnya | DarkVishnya used brute-force attack to obtain login data.<sup>\[14\]</sup> | 
| G0035 | Dragonfly | Dragonfly has attempted to brute force credentials to gain access.<sup>\[15\]</sup> | 
| G1003 | Ember Bear | Ember Bear used the `su-bruteforce` tool to brute force specific users using the `su` command.<sup>\[16\]</sup> | 
| G0053 | FIN5 | FIN5 has has used the tool GET2 Penetrator to look for remote login and hard-coded credentials.<sup>\[17\]</sup><sup>\[18\]</sup> | 
| G0117 | Fox Kitten | Fox Kitten has brute forced RDP credentials.<sup>\[19\]</sup> | 
| G1001 | HEXANE | HEXANE has used brute force attacks to compromise valid credentials.<sup>\[20\]</sup> | 
| S0599 | Kinsing | Kinsing has attempted to brute force hosts over SSH.<sup>\[21\]</sup> | 
| G0049 | OilRig | OilRig has used brute force techniques to obtain credentials.<sup>\[22\]</sup><sup>\[23\]</sup> | 
| C0022 | Operation Dream Job | During Operation Dream Job, Lazarus Group performed brute force attacks against administrator accounts.<sup>\[24\]</sup> | 
| S0378 | PoshC2 | PoshC2 has modules for brute forcing local administrator and AD user accounts.<sup>\[25\]</sup> | 
| S0583 | Pysa | Pysa has used brute force attempts against a central management console, as well as some Active Directory accounts.<sup>\[26\]</sup> | 
| S0650 | QakBot | QakBot can conduct brute force attacks to capture credentials.<sup>\[27\]</sup><sup>\[28\]</sup><sup>\[29\]</sup> | 
| G1057 | ShinyHunters | ShinyHunters has performed brute force attacks against edge devices, such as VPNs or firewall solutions.<sup>\[30\]</sup> | 
| G1053 | Storm-0501 | Storm-0501 has leveraged brute force attacks to obtain credentials.<sup>\[31\]</sup> | 
| G0010 | Turla | Turla may attempt to connect to systems within a victim's network using `net use` commands and a predefined list or collection of passwords.<sup>\[32\]</sup> | 
| G1055 | VOID MANTICORE | VOID MANTICORE has conducted brute-force attempts against organizational VPN infrastructure.<sup>\[33\]</sup> | 

| ID | Mitigation | Description | 
|---|---|---|
| M1036 | Account Use Policies | Set account lockout policies after a certain number of failed login attempts to prevent passwords from being guessed. Too strict a policy may create a denial of service condition and render environments un-usable, with all accounts used in the brute force being locked-out. Use conditional access policies to block logins from non-compliant devices or from outside defined organization IP ranges.<sup>\[34\]</sup> Consider blocking risky authentication requests, such as those originating from anonymizing services/proxies.<sup>\[35\]</sup> | 
| M1032 | Multi-factor Authentication | Use multi-factor authentication. Where possible, also enable multi-factor authentication on externally facing services. | 
| M1027 | Password Policies | Refer to NIST guidelines when creating password policies.<sup>\[36\]</sup> | 
| M1018 | User Account Management | Proactively reset accounts that are known to be part of breached credentials either immediately, or after detecting bruteforce attempts. | 

| ID | Name | Analytic ID | Analytic Description | 
|---|---|---|---|
| DET0463 | Brute Force Authentication Failures with Multi-Platform Log Correlation | AN1275 | High volume of failed logon attempts followed by a successful one from a suspicious user, host, or timeframe | 
|  |  | AN1276 | Multiple authentication failures for valid or invalid users followed by success from same IP/user | 
|  |  | AN1277 | Password spraying or brute force attempts across user pool within short time intervals | 
|  |  | AN1278 | Multiple failed authentications in unified logs (e.g., loginwindow or sshd) | 
|  |  | AN1279 | Excessive login attempts followed by success from SaaS apps like O365, Dropbox, etc. |
