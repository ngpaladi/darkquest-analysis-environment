export E1039_ROOT=/opt/e1039

# E1039 Resource
export E1039_RESOURCE=$E1039_ROOT/resource
export  TRIGGER_ROOT=$E1039_RESOURCE/trigger
export GEOMETRY_ROOT=$E1039_RESOURCE/geometry

# E1039 Share
if [ $E1039_SHARE ] ; then # Clean up the old components
    function DropEleFromPath {
	local -r NAME=$1
	local -r  ELE=$2
	local -r CONT=$(eval "echo :\$$NAME:" | sed -e 's/:/::/g' -e "s%:$ELE:%%g" -e 's/:\+/:/g' -e 's/^://' -e 's/:$//'  -e 's/\ /\\ /g')
	eval "$NAME=$CONT"
    }
    DropEleFromPath PATH            $E1039_SHARE/bin
    DropEleFromPath CPATH           $E1039_SHARE/include
    DropEleFromPath LIBRARY_PATH    $E1039_SHARE/lib
    DropEleFromPath LIBRARY_PATH    $E1039_SHARE/lib64
    DropEleFromPath LD_LIBRARY_PATH $E1039_SHARE/lib
    DropEleFromPath LD_LIBRARY_PATH $E1039_SHARE/lib64
    unset -f DropEleFromPath
fi

export E1039_SHARE=$E1039_ROOT/share
export LC_ALL=C

export LHAPDF_DATA_PATH=$E1039_SHARE/share/LHAPDF:/cvmfs/sft.cern.ch/lcg/external/lhapdfsets/current

FN_THISROOT=$E1039_SHARE/root/bin/thisroot.sh
# test -e $FN_THISROOT && sed -i 's/SHELLNAME=$(getTrueShellExeName)/SHELLNAME="bash"/g' $FN_THISROOT
test -e $FN_THISROOT && cd $E1039_SHARE/root && source ./bin/thisroot.sh && cd -
# test -e $FN_THISROOT && source $FN_THISROOT
unset FN_THISROOT

FN_GEANT4=$E1039_SHARE/bin/geant4.sh
test -e $FN_GEANT4 && cd $E1039_SHARE/bin && source ./geant4.sh && cd -
# test -e $FN_GEANT4 && source $FN_GEANT4
unset FN_GEANT4

export     PYTHIA8=$E1039_SHARE/share/Pythia8
export PYTHIA8DATA=$PYTHIA8/xmldoc

export              PATH=$E1039_SHARE/bin:$PATH
export             CPATH=$E1039_SHARE/include:$CPATH
export      LIBRARY_PATH=$E1039_SHARE/lib:$E1039_SHARE/lib64:$LIBRARY_PATH
export   LD_LIBRARY_PATH=$E1039_SHARE/lib:$E1039_SHARE/lib64:$LD_LIBRARY_PATH
export ROOT_INCLUDE_PATH=$E1039_SHARE/include/GenFit:$E1039_SHARE/include/mysql:$E1039_SHARE/include/Geant4

export ROOT_INCLUDE_PATH_E1039_SHARE=$ROOT_INCLUDE_PATH

# E1039 Core
if [ $E1039_CORE ] ; then # Clean up the old components
    function DropEleFromPath {
        local -r NAME=$1
        local -r  ELE=$2
        local -r CONT=$(eval "echo :\$$NAME:" | sed -e 's/:/::/g' -e "s%:$ELE:%%g" -e 's/:\+/:/g' -e 's/^://' -e 's/:$//'  -e 's/\ /\\ /g')
        eval "$NAME=$CONT"
    }
    DropEleFromPath PATH            $E1039_CORE/bin
    DropEleFromPath CPATH           $E1039_CORE/include
    DropEleFromPath LIBRARY_PATH    $E1039_CORE/lib
    DropEleFromPath LD_LIBRARY_PATH $E1039_CORE/lib
    unset -f DropEleFromPath
fi

export E1039_CORE=$E1039_ROOT/core
export OFFLINE_MAIN=$E1039_CORE
export   MY_INSTALL=$E1039_CORE

if [ -z "$E1039_RESOURCE" ] ; then
    echo "E1039_RESOURCE is not defined.  Probably this program won't work."
fi
if [ -z "$E1039_SHARE" ] ; then
    echo "E1039_SHARE is not defined.  Probably this program won't work."
fi

export            PATH=$E1039_CORE/bin:$PATH
export           CPATH=$E1039_CORE/include:$CPATH
export    LIBRARY_PATH=$E1039_CORE/lib:$LIBRARY_PATH
export LD_LIBRARY_PATH=$E1039_CORE/lib:$LD_LIBRARY_PATH

if [ -d $E1039_CORE/include ] ; then
    export ROOT_INCLUDE_PATH=$(find $E1039_CORE/include -type d -printf '%p:')$ROOT_INCLUDE_PATH_E1039_SHARE
fi

if [ -d $E1039_CORE/macros ] ; then
    export ROOT_INCLUDE_PATH=$(find $E1039_CORE/macros -type d -printf '%p:')$ROOT_INCLUDE_PATH
fi