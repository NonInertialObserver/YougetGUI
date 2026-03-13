# encoding = utf-8
from you_get import common

test_url="https://www.bilibili.com/video/BV13S4y1v7ch/?spm_id_from=888.80997.embed_other.whitelist&t=9.32112&bvid=BV13S4y1v7ch"



if __name__ == '__main__':
    common.any_download(test_url, output_dir='.', merge=True)