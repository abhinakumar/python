import hvac
import os
vault_key = os.environ.get("VAULT_KEY")
vault_url = 'http://127.0.0.1:8200'
vault_clint=hvac.Client(url=vault_url,token=vault_key)
secret_key = vault_clint.secrets.kv.v2.read_secret_version(path="myapp",mount_point='secret')
api_key=secret_key["data"]["data"]['db_pass']
print(api_key)

