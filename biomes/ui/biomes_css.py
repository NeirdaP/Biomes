from biomes.utils import utils
from qtpy import QtGui

PALETTE = QtGui.QPalette()
HIGHLIGHT_COLOR = PALETTE.highlight().color().name()
LINK_COLOR = PALETTE.link().color().name()
MID_COLOR = PALETTE.mid().color().name()
DARK_COLOR = PALETTE.dark().color().name()
SLIDER_COLOR = "#237482"
BIOMES_CSS = """

QCheckBox[objectName^="VisibilityCheckBox"]::indicator 
    {
        width: auto;
        height: auto;
    }
    
QCheckBox[objectName^="VisibilityCheckBox"]::indicator:Unchecked
    {
        background-image: url(""" + utils.get_icon_path("hidden.png") + """);
        background-size: contain;
        background-repeat: no-repeat;
        background-position: center;
        
    }

QCheckBox[objectName^="VisibilityCheckBox"]::indicator:Checked
    {
        background-image: url(""" + utils.get_icon_path("visible.png") + """);
        background-size: contain;
        background-repeat: no-repeat;
        background-position: center;
    }

QCheckBox[objectName^="SurfaceStateCheckbox"]::indicator 
    {
        width: auto;
        height: auto;
    }
    
QCheckBox[objectName^="SurfaceStateCheckbox"]::indicator:Unchecked
    {
        background-image: url(""" + utils.get_icon_path("minus.png") + """);
        background-size: contain;
        background-repeat: no-repeat;
        background-position: center;
        
    }
    
QCheckBox[objectName^="SurfaceStateCheckbox"]::indicator:Checked
    {
        background-image: url(""" + utils.get_icon_path("plus.png") + """);
        background-size: contain;
        background-repeat: no-repeat;
        background-position: center;
    }
    
QSlider{
    margin: 2px;
}
QSlider::groove:horizontal {
    border: 2px solid #999999;
    height: 20px;
}

QSlider::handle:horizontal {
    background: """ + LINK_COLOR + """;
    width: 5px;
    margin: -3px 0; /* handle is placed by default on the contents rect of the groove. Expand outside the groove */
    border-radius: 3px;
}

QSlider::add-page:horizontal {
    background: """ + DARK_COLOR + """;
}

QSlider::sub-page:horizontal {
    background: """ + SLIDER_COLOR + """;
}

QLineEdit[objectName^="SliderLineEdit"]{
     background-color: rgba(0, 0, 0, 0); 
}

QScrollArea {
    border: none;
}

QTableWidget{
    border: none;
}

"""