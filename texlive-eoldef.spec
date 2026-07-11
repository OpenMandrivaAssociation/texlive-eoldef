%global tl_name eoldef
%global tl_revision 76050

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1
Release:	%{tl_revision}.1
Summary:	Define commands which absorb the whole source line as arguments
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/generic/eoldef
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/eoldef.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/eoldef.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This macro allows you to define commands that take the entire source
line as arguments. Usage: \eoldef <control sequence> <parameter text> {
<replacement text>} defines a control sequence that is delimited by the
end-of-line in addition to the specified parameter text. For instance,
\eoldef\test#1:#2{} and \test abc:def will give #1 = abc, #2 = def.
\eolgdef is the \global variant to \eoldef. Like \verb|...|, \eoldef'd
commands may generally not be used as part of another command's argument
as it changes catcodes. However, if you must use it in environments
where catcodes are frozen, you may follow the command with a braced
argument, eg. \test{#1:#2} using the previous example. This package may
be used in plain TeX or LaTeX by \input{eoldef}.

