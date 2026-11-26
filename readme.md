# MFE - The Maude Formal Environment

The *Maude Formal Environment* (MFE) is an executable and highly extensible software infrastructure within which a user can interact with several tools to mechanically verify properties of [Maude](http://maude.cs.illinois.edu) specifications. In MFE, tools can interoperate to discharge proof obligations of different nature without switching between different tool environments. The integration of different tools inside MFE's common environment presents the user with a consistent user interface, a mechanism to keep track of pending proof obligations, and allows the execution of several instances of each tool, among other features.

The tool is under a major refactoring, and its latest version only offers the tools SCC, CRC and ChC. 
Please, see specific information on the tools for their restrictions and specific use. 

## Where to Start?

The project's documentation is maintained in the [Wiki section](https://github.com/maude-team/MFE/wiki). Please visit:

 * [Installation] for installation and configuration instructions.
 * [Use] for use instructions.
 * [Tools] for a list of tools available in MFE's latest release.
 <!-- * [Maude++] for a brief explanation on how the Maude system has been extended with new operators to handle calls to the CETA library and termination back-ends.-->

[Installation]: https://github.com/maude-team/MFE/wiki/How-to-install-the-tool
[Use]:          https://github.com/maude-team/MFE/wiki/How-to-use-the-tool
[Tools]:        https://github.com/maude-team/MFE/wiki/Tools-available

## Papers on the MFE
 * F. Durán, C. Rocha, J. M. Álvarez: *Tool Interoperability in the Maude Formal Environment*. CALCO 2011. Lecture Notes in Computer Science, 2011, Volume 6859/2011, 400-406, DOI: 10.1007/978-3-642-22944-2_30
 * F. Durán, C. Rocha, J. M. Álvarez: *Towards a Maude Formal Environment. Formal Modeling: Actors, Open Systems, Biological Systems*. Lecture Notes in Computer Science, 2011, Volume 7000/2011, 329-351, DOI: 10.1007/978-3-642-24933-4_17.

<!--
To-dos:
 - check that the spec satisfies the restrictions: left-linear, non-conditional, enfomorphic comm ops,  
-->