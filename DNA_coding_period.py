'''''''''''''''''''''''''''''''''''''''''
Binarization / Debinarization : bytes_to_bits(byte_string) / bits_to_bytes(binary_string)

# Periodic Random DNA Coding Rinf-P#
Rinf-P# Encoding / Decoding : Rinf_encoding(binary_string, period_number) / Rinf_decoding(base_string, period_number)

# Periodic Random DNA Coding R1-P16     ## Fixed Period to 16, containig background noises
R1-P16 Encoding / Decoding : R1_encoding(binary_string) / R1_decoding(base_string)
'''''''''''''''''''''''''''''''''''''''''

import random
import numpy as np

# -------------------- Binerization / Debinarization --------------------
def bytes_to_bits(b: bytes):
    return ''.join(f'{byte:08b}' for byte in b)

def bits_to_bytes(bit_string: str) -> bytes:
    if len(bit_string) % 8 != 0:
        bit_string = bit_string[:len(bit_string) - (len(bit_string) % 8)]
    return bytes(int(bit_string[i:i+8], 2) for i in range(0, len(bit_string), 8))


# -------------------- DNA Coding Rinf-Period#--------------------
def Rinf_encoding(bin_str: str, period_number: int) -> str:
    dic = ['CA','CC','CG','CT','GA','GC','GG','GT','TA','TC','TG','TT','AA','AC','AG','AT',
           'CA','CC','CG','CT','GA','GC','GG','GT','TA','TC','TG','TT','AA','AC','AG','AT']
    bin_dic = [f'{i:04b}' for i in range(16)]
    out = []
    L = len(bin_str) // 4
    for i in range(L):
        unit = bin_str[4*i:4*i+4]
        idx = bin_dic.index(unit) - int(i % period_number)
        idx %= len(dic)
        out.append(dic[idx])
    return ''.join(out)

def Rinf_decoding(base_seq: str, period_number: int) -> str:
    units = [base_seq[i:i+2] for i in range(0, len(base_seq), 2)]
    dic = ['CA','CC','CG','CT','GA','GC','GG','GT','TA','TC','TG','TT','AA','AC','AG','AT']
    bin_dic = [f'{i:04b}' for i in range(16)] * 2
    out = []
    for i,u in enumerate(units):
        if u not in dic:
            out.append('0000')
            continue
        idx = (dic.index(u) + int(i % period_number)) % len(bin_dic)
        out.append(bin_dic[idx])
    return ''.join(out)


# -------------------- DNA Coding R1-P16--------------------
def R1_encoding(bin):
    dic = ['AC','AC','AG','AG','AT','AT','TA','TA','TC','TG','GA','GC','GT','CA','CG','CT','AC','AC','AG','AG','AT','AT','TA','TA','TC','TG','GA','GC','GT','CA','CG','CT']
    bin_dic = ['0000','0001','0010','0011','0100','0101','0110','0111','1000','1001','1010','1011','1100','1101','1110','1111']
    bin_lib = []
    for i in range(0,int(len(bin)/4)):
        bin_unit = bin[4*i:4*i+4]
        bin_lib.append(bin_unit)
    base_seq = []
    for i in range(0,len(bin_lib)):
        base_seq.append(dic[bin_dic.index(bin_lib[i])-int(i%8)])
    base_seq = ''.join(base_seq)
    return base_seq

def R1_decoding(base_seq):
    base_list = [base_seq[i:i+2] for i in range(0, len(base_seq), 2)]
    for j in range(0,len(base_list)):
        if base_list[j] == 'AA':
            base_list[j] = random.choice(['AC','AG','AT','CA','GA','TA'])
        elif base_list[j] == 'CC':
            base_list[j] = random.choice(['CA','CG','CT','AC','GC','TC'])
        elif base_list[j] == 'GG':
            base_list[j] = random.choice(['GC','GA','GT','AG','CG','TG'])
        elif base_list[j] == 'TT':
            base_list[j] = random.choice(['TC','TG','TA','AT','CT','GT'])
    dic = ['AC','AC','AG','AG','AT','AT','TA','TA','TC','TG','GA','GC','GT','CA','CG','CT']
    bin_dic = ['0000','0001','0010','0011','0100','0101','0110','0111','1000','1001','1010','1011','1100','1101','1110','1111','0000','0001','0010','0011','0100','0101','0110','0111','1000','1001','1010','1011','1100','1101','1110','1111']
    bin_seq = []
    for i in range(0,len(base_list)):
        random_index = random.choice([index for index, value in enumerate(dic) if value == base_list[i]])
        bin_seq.append(bin_dic[random_index+int(i%8)])
    bin_seq = ''.join(bin_seq)
    return bin_seq