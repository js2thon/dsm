import rsa

# 汇总各类加解密算法调用示例rsa、aes、sm4
# 1.非对称加解密rsa实现
class rsa_algorithm():

    @classmethod
    def create_rsa_keys(cls,bit_num=1024):
        public_key,private_key = rsa.newkeys(bit_num)

        public_pem = public_key.save_pkcs1()
        with open('public.pem','wb+') as f:
            f.write(public_pem)

        private_pem = private_key.save_pkcs1()
        with open('private.pem','wb+') as f:
            f.write(private_pem)
    @classmethod
    def encrypt_with_rsa(cls,plain_data):
        with open('public.pem','rb') as publickey_file:
            p = publickey_file.read()

        public_key = rsa.PublicKey.load_pkcs1(p)
        plain_data = plain_data.encode('utf-8')
        cipher_data = rsa.encrypt(plain_data,public_key)
        # print(cipher_data.decode('utf-8','ignore'))
        return cipher_data
    @classmethod
    def decrypt_with_rsa(cls,cipher_data):
        with open('private.pem','rb') as privatekey_file:
            p = privatekey_file.read()
        private_key = rsa.PrivateKey.load_pkcs1(p)
        plain_data = rsa.decrypt(cipher_data,private_key).decode()
        # print(plain_data)
        return plain_data

# 2.对称加密aes实现
class aes_algorithm():
    pass

# 3.国密对称加密sm4实现
class sm4_algorithm():
    pass

if __name__ == '__main__':

    rsa_algorithm.create_rsa_keys()
    cipher = rsa_algorithm.encrypt_with_rsa('pwd')
    plain = rsa_algorithm.decrypt_with_rsa(cipher)
    print("cipher>>>: ",cipher,'\n',"plain>>>: ",plain)


