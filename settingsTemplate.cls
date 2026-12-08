\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{settingsTemplate}

\DeclareOption*{\PassOptionsToClass{\CurrentOption}{report}}
\ProcessOptions\relax
\LoadClass[a4paper]{report}

\RequirePackage[a4paper]{geometry}

\raggedbottom

\setlength{\topmargin}{0.0in}
\setlength{\oddsidemargin}{1.46cm}
\setlength{\evensidemargin}{-0.54cm}
\setlength{\marginparwidth}{0pt}
\setlength{\marginparsep}{2cm}
\setlength{\textheight}{9.0in}
\setlength{\textwidth}{15cm}
