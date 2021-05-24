#!/opt/python-3.7.3/bin/python3.7
from collections import defaultdict
from pathlib import Path
import re
import csv


class FilterModule(object):

    @staticmethod
    def filters():
        return {
            'image_size': FilterModule.image_size,
            'bootflash_free_space': FilterModule.bootflash_free_space,
            'check_capacity': FilterModule.check_capacity,
            'upgrade_report': FilterModule.upgrade_report,
        }

    @staticmethod
    def image_size(image_list):
        size_total = 0
        if len(image_list) > 0:
            for image_name in image_list:
                image_size = Path(image_name).stat().st_size
                size_total += image_size
            return int(size_total)
        else:
            return False

    @staticmethod
    def bootflash_free_space(filesystem_info):
        available_bytes = False
        free_space_patt = re.compile(r'(?P<bytes_free>\d+)(?:\s+bytes free)')
        for line in filesystem_info:
            if free_space_patt.search(line):
                match = free_space_patt.search(line)
                available_bytes = int(match.group('bytes_free'))
        return available_bytes

    @staticmethod
    def check_capacity(available_free_space, free_space_needed):
        # additional space is set to 100Megabytes + total os(es) space
        additional_space = 104857600
        space_needed = int(free_space_needed) + int(additional_space)
        if space_needed < int(available_free_space):
            return True
        else:
            return False

    @staticmethod
    def upgrade_report(ansible_host, image_name, upgrade_capable, images_total_size, free_bootflash_space, filename):

        if upgrade_capable:
            upgrade_capable = "YES"
        else:
            upgrade_capable = "NO"
        with open(filename, 'a') as f:
            csv_writer = csv.writer(f)
            csv_writer.writerow([ansible_host, free_bootflash_space,
                                 image_name, images_total_size,
                                 upgrade_capable])

    @staticmethod
    def clean_bootvar(bootvar_info):
        return_list = list()
        bootf_patt = re.compile('bootflash:(\S+.bin)')
        for line in bootvar_info:
            if "BOOT variable" in line:
                boot_images = line.split(';')
        if boot_images:
            for line in boot_images:
                if bootf_patt.search(line):
                    match = bootf_patt.search(line)
                    return_list.append(match[1])
            return return_list
