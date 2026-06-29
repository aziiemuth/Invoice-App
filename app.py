import os
import sys

# Suppress Fontconfig error on Windows (from WeasyPrint's native library)
# Point to a valid fontconfig configuration file
if sys.platform == 'win32':
    # Get the directory of this script
    base_dir = os.path.dirname(os.path.abspath(__file__))
    fonts_conf = os.path.join(base_dir, 'fonts.conf')
    if os.path.exists(fonts_conf):
        os.environ['FONTCONFIG_FILE'] = fonts_conf
        os.environ['FONTCONFIG_PATH'] = base_dir

from app import create_app

# Create Flask application
app = create_app(os.getenv('FLASK_ENV', 'development'))

if __name__ == '__main__':
    # Run on all available IP addresses on port 4444
    app.run(host='0.0.0.0', port=4444, debug=True)
