# Fedora packaging for the Faba icon theme, which Fedora retired but Regolith's looks use.
# Debian's faba-icon-theme 4.3 is upstream's v4.3 tag; it depends on gnome-icon-theme and hicolor-icon-theme.
%global debug_package %{nil}

Name:           faba-icon-theme
Version:        4.3
Release:        1%{?dist}
Summary:        Faba icon theme, the base of the Moka icon theme
License:        CC-BY-SA-4.0 AND GPL-3.0-only
URL:            https://github.com/snwh/faba-icon-theme
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  meson
Requires:       gnome-icon-theme
Requires:       hicolor-icon-theme

%description
Faba is a stylized Linux desktop icon set by Sam Hewitt, packaged here for the
Regolith looks that use it (as Debian and Ubuntu ship it).

%prep
%autosetup

%build
%meson
%meson_build

%install
%meson_install

%files
%license LICENSE_CC-BY-SA LICENSE_GPL
%doc README.md AUTHORS
%{_datadir}/icons/Faba/

%changelog
* Fri Dec 04 2026 Joseph Moon <joemoonmeta@meta.com> - 4.3-1
- Initial Fedora packaging for Regolith (the Debian package's version and dependencies)
