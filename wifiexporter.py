
"""
WiFiExporter - v0.1.0

Export and back up saved Wi-Fi profiles on Windows.
"""

import subprocess as sp
from zipfile import ZipFile
from glob import glob
import shutil
import os

FOLDER_NAME = 'WLAN_EXPORT_PROFILE'
ZIPFILE_NAME = 'wifi'

def wifi_export(folder_name: str = FOLDER_NAME, zipfile_name: str = ZIPFILE_NAME):
    """
    wifi_export(folder_name: str, zipfile_name: str)

    Exports saved Wi-Fi profiles, packages them into a ZIP archive,
    and removes the temporary export directory.
    """
    os.makedirs(name=folder_name, exist_ok=True)

    try:
        c = sp.run(
            f'netsh wlan export profile key=clear folder={folder_name}',
            shell=True,
            text=True
        )

        with ZipFile(f'{zipfile_name}.zip', 'w') as zip_file:
            for file in glob(f'{folder_name}/*.xml'):
                zip_file.write(file)

        shutil.rmtree(folder_name)
    
        return c.stdout
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    wifi_export()
