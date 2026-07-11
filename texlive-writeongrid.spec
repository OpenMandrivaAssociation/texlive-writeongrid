%global tl_name writeongrid
%global tl_revision 77353

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1.9
Release:	%{tl_revision}.1
Summary:	Write on grid lines
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/writeongrid
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/writeongrid.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/writeongrid.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
An environment to create grids (type 5x5 or Seyes or Ruled) and commands
to write texts "right" on the lines.

