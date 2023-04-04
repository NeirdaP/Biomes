from .utils import utils


BIOMES_CSS = """

QCheckBox::indicator 
    {
        width: auto;
        height: auto;
    }
    
QCheckBox::indicator:Unchecked
    {
        background-image: url(""" + utils.get_icon_path("visible.png") + """);
        background-size: contain;
        background-repeat: no-repeat;
        background-position: center;
        
    }

QCheckBox::indicator:Checked
    {
        background-image: url(""" + utils.get_icon_path("hidden.png") + """);
        background-size: contain;
        background-repeat: no-repeat;
        background-position: center;
    }

"""