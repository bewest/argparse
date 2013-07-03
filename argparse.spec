Summary: Argparse
Name: python-argparse
Version: 1.0.0
Group: Sirca/Tools
Vendor: SIRCA Ltd
License: Proprietary
Source0: %source
URL: %url
Release: %revision
BuildArch: noarch

Requires: python >= 2.6.6

%define pyname %(echo %name | sed -e 's/-/_/g')

%description
This package contains argparse, from commit %commit, branch %branch

# Prepare the build.  Nothing to do.
%prep
echo "Preparing"

%setup

%clean
echo "Cleaning"

# Compile everything
%build
rm -rf $RPM_BUILD_ROOT
echo "Building"
# Nothing to build as this is a python programA

%install
# Simple copy as this is a python program
echo "Installing"
ls
pwd
mkdir -p $RPM_BUILD_ROOT/%{python_sitelib}/%pyname
cp -r %source_dir_name/argparse.py $RPM_BUILD_ROOT/%{python_sitelib}/%pyname
rm -fr $RPM_BUILD_ROOT/%{python_sitelib}/%source_dir_name/test

# Install applications
mkdir -p $RPM_BUILD_ROOT/usr/bin

%post

%files
%defattr(-,root,root)
%{python_sitelib}/%pyname

