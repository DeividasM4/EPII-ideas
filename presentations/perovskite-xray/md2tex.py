#!/usr/bin/env python3
"""Convert transcript.md to transcript.tex (then: latexmk -xelatex transcript.tex)."""
import re, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'transcript.md'
dst = sys.argv[2] if len(sys.argv) > 2 else 'transcript.tex'
md = open(src, encoding='utf8').read()

def esc(t):
    t = t.replace('\\', '\\textbackslash{}')
    for a, b in [('&', '\\&'), ('%', '\\%'), ('#', '\\#'), ('_', '\\_'), ('$', '\\$')]:
        t = t.replace(a, b)
    return t.replace('µ', '\\textmu{}').replace('³', '\\textsuperscript{3}').replace('²', '\\textsuperscript{2}')

def inline(t):
    links, codes = [], []
    def lk(m): links.append((m.group(1), m.group(2))); return f'@@L{len(links)-1}@@'
    def cd(m): codes.append(m.group(1)); return f'@@C{len(codes)-1}@@'
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lk, t)
    t = re.sub(r'`([^`]+)`', cd, t)
    t = esc(t)
    t = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', t)
    t = re.sub(r'\*(.+?)\*', r'\\textit{\1}', t)
    t = re.sub(r'"([^"]+)"', r"``\1''", t)
    for i, c in enumerate(codes): t = t.replace(f'@@C{i}@@', '\\path{' + c + '}')
    for i, (a, u) in enumerate(links): t = t.replace(f'@@L{i}@@', '\\href{' + u + '}{' + esc(a) + '}')
    return t

out, inlist = [], False
for line in md.split('\n'):
    if line.startswith('- '):
        if not inlist: out.append('\\begin{itemize}'); inlist = True
        out.append('\\item ' + inline(line[2:])); continue
    if inlist: out.append('\\end{itemize}'); inlist = False
    if line.startswith('# '): out.append('\\doctitle{' + inline(line[2:]) + '}')
    elif line.startswith('## '): out.append('\\slidehead{' + inline(line[3:]) + '}')
    elif line.strip() == '---': out.append('\\rulebreak')
    elif line.strip() == '': out.append('')
    else: out.append(inline(line))
if inlist: out.append('\\end{itemize}')

pre = r'''% Generated from transcript.md by md2tex.py; edit the Markdown and regenerate.
\documentclass[10.5pt,a4paper]{article}
\usepackage[a4paper,margin=24mm,top=22mm,bottom=24mm]{geometry}
\usepackage{fontspec,xcolor,enumitem,fancyhdr,needspace,amssymb}
\usepackage[hidelinks]{hyperref}
\usepackage{url}
\setmainfont{FiraSans}[Extension=.otf,UprightFont=*-Regular,ItalicFont=*-Italic,BoldFont=*-SemiBold,BoldItalicFont=*-SemiBoldItalic]
\definecolor{burg}{HTML}{7B0040}\definecolor{grey}{HTML}{8A8A8A}\definecolor{lgrey}{HTML}{D9D9D9}
\hypersetup{colorlinks=true,urlcolor=burg,linkcolor=burg,pdftitle={Transcript: Low-dose X-ray imaging with perovskite films}}
\setlength{\parindent}{0pt}\setlength{\parskip}{6pt}\linespread{1.12}
\setlist[itemize]{label={\tiny\color{burg}$\blacksquare$},leftmargin=1.3em,itemsep=2pt,topsep=2pt}
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\footnotesize\color{grey}Low-dose perovskite X-ray imaging \textperiodcentered{} transcript}
\fancyfoot[R]{\footnotesize\color{burg}\textbf{\thepage}}
\newcommand{\doctitle}[1]{{\color{burg}\rule[-1.5mm]{1.3mm}{8mm}}\hspace{3mm}{\LARGE\bfseries\color{burg}#1}\par\vspace{2mm}}
\newcommand{\slidehead}[1]{\par\vspace{7pt}\needspace{5\baselineskip}{\large\bfseries\color{burg}#1}\par\vspace{-2pt}}
\newcommand{\rulebreak}{\par\vspace{2pt}{\color{lgrey}\rule{\linewidth}{0.4pt}}\par}
\urlstyle{same}
\begin{document}
'''
open(dst, 'w', encoding='utf8').write(pre + '\n'.join(out) + '\n\\end{document}\n')
