import os

from django.conf import settings
from django.core.management import call_command

def common_load_fixture(migration_filename):
    settings_file = settings.SETTINGS_MODULE
    env_name = settings_file.split('.')[-1] # 8-2-15にて追加

    target = os.path.splitext(migration_filename)[0].replace('migrations', 'fixtures')
    base_yaml_name = target + '/base.yaml'
    env_yaml_name = target + '/' + env_name + '.yaml' # 8-2-15にて追加

    # 以下8-2-15にて加筆修正
    # 共通データ
    if os.path.isfile(base_yaml_name):
        call_command('loaddata', '--settings', settings_file, '--format=yaml', base_yaml_name)
    
    # 環境別データ
    if os.path.isfile(env_yaml_name):
         call_command('loaddata', '--settings', settings_file, '--format=yaml', env_yaml_name)
