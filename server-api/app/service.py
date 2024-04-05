from asyncio.log import logger
import json
import logging
import os
import config

from model import Client

class Service():

    if __name__ == '__init__':
        logging.basicConfig(filename='./service.log', encoding='utf-8', level=logging.DEBUG)
        logger = logging.getLogger()


    # 从文件加载配置文件
    def load_config(self):
        box_config = {}
        path = config.config_path
        with open(path, encoding='utf-8') as f:
            box_config = json.load(f)
            logger.info('[service-load_config] 读取配置文件完成')
        return box_config


    # 写入配置文件
    def save_config(self, box_config):
        path = config.config_path
        with open(path, "w", encoding='utf-8') as f:
            json.dump(box_config, f)
            logger.info('[service-save_config] 写入配置文件完成')


    # 创建新账号json对象
    def build_client(self, email, id, tag):
        client = {}
        client['uuid'] = id
        client['name'] = email
        if 'reality' == tag:
            client['flow'] = 'xtls-rprx-vision'
        logger.info('[service-new_client] 创建新账号 [%s] - [%s]', tag, str(client))
        return client


    # 添加新账号功能
    def add_client(self, id, email):

        logger.info('[service-add_client] email:[%s], id:[%s]', email, id)

        box_config = self.load_config()
        inbounds = box_config['inbounds']

        for inbound in inbounds:
            tag = inbound['tag']
            users = inbound['users']
            # email相同的 直接跳过
            for user in users:
                if user.get('name') is not None and email == user['name']:
                    logging.warn('[service-add_client] [%s]- [%s] 邮箱账号已存在，结束', tag, email)
                    return
            client = self.build_client(email, id, tag)
            users.append(client)
        
        self.save_config(box_config)

        os.system('service sing-box restart')



    # 删除账号功能
    def delete_client(self, email):

        logger.info('[service-delete_client] email:[%s]', email)

        box_config = self.load_config()
        inbounds = box_config['inbounds']
        for inbound in inbounds:
            tag = inbound['tag']
            logging.info('[service-delete_client] tag: [%s]', tag)
            users = inbound['users']
            # email查重删除
            users = list(filter(lambda user : user.get('name') is None or email != user['name'], users))
            inbound['users'] = users

        logger.info('[service-delete_client] 删除匹配到的账号')
        self.save_config(box_config)
        
        os.system('service sing-box restart')


    # 同步账号功能
    def sync_client(self, clients: list[Client]):
        
        logger.info('[service-sync_client] clients:[%s]', clients)

        box_config = self.load_config()
        inbounds = box_config['inbounds']
        for inbound in inbounds:
            tag = inbound['tag']
            if tag != 'reality' or tag != 'ws':
                pass
            logger.info('[service-sync_client] tag: [%s]', tag)
            update_users = []
            for account in clients:
                update_user = self.build_client(account.email, account.id, tag)
                update_users.append(update_user)
            inbound['users'] = update_users

        logger.info('[service-sync_client] 同步账号到文件')
        self.save_config(box_config)

        os.system('service sing-box restart')
