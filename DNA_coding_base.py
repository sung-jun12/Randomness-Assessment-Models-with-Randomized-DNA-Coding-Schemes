'''''''''''''''''''''''''''''''''''''''''
Base conversion(binary -> base-N) : Conversion(bin_string,Base_number)
Base conversion(base-N string -> binary) : Deconversion(base_string, base_number)

# Simple Mapping
Simple Mapping Encoding/Decoding : Encoding_Mapping(bin_string) / Decoding_Mapping(base_sequence)

# Monomer Coding 
R_infinite Random Encoding/Decoding : Encoding_Rinf_B4(bin_string) / Decoding_Rinf_B4(base_sequence)
R_0 Random Encoding/Decoding : Encoding_R0_B3(bin_string) / Decoding_R0_B3(base_sequence)

# Dimer Coding
R_infinite Random Encoding/Decoding : Encoding_Rinf_B16(bin_string) / Decoding_Rinf_B16(base_sequence)
R_2 Ranodm Encoding/Decoding : Encoding_R2_B15(bin_string) / Decoding_R2_B15(base_sequence)
R_1 Random Encoding/Decoding : Encoding_R1_B12(bin_string) / Decoding_R1_B12(base_sequence)
R_0 Random Encoding/Decoding : Encoding_R0_B9(bin_string) / Decoding_R0_B9(base_sequence)
'''''''''''''''''''''''''''''''''''''''''
import numpy as np

def Conversion(bin_string,Base_num):
    bin_string = int(bin_string,2)
    arr =[]
    while bin_string//Base_num !=0 :
        arr.append(bin_string%Base_num)
        bin_string//=Base_num
    arr.append(bin_string%Base_num)

    for i in range(len(arr)) :
        if arr[i]==10:
            arr[i]="a"
        elif arr[i]==11:
            arr[i]="b"
        elif arr[i]==12:
            arr[i]="c"
        elif arr[i]==13:
            arr[i]="d"
        elif arr[i]==14:
            arr[i]="e"
        elif arr[i]==15:
            arr[i]="f"
    conv_str = "".join(list(map(str,reversed(arr))))
    return conv_str

def Deconversion(base_str,Base_num):
    Base_str = int(base_str,Base_num)
    arr =[]
    while Base_str//2 != 0 :
        arr.append(Base_str%2)
        Base_str//= 2
    arr.append(Base_str%2)
    for i in range(len(arr)) :
        if arr[i]==10:
            arr[i]="a"
        elif arr[i]==11:
            arr[i]="b"
        elif arr[i]==12:
            arr[i]="c"
        elif arr[i]==13:
            arr[i]="d"
        elif arr[i]==14:
            arr[i]="e"
        elif arr[i]==15:
            arr[i]="f"
    conv_str = "".join(list(map(str,reversed(arr))))
    return conv_str

def Encoding_Mapping(bits):
    split_2bit = list(map(''.join, zip(*[iter(bits)] * 2)))
    dic = {'00': 'A', '01': 'C', '10': 'G', '11': 'T'}
    to_base_str = ''.join([dic[split_2bit[n]] for n in range(len(split_2bit))])
    return to_base_str

def Decoding_Mapping(bases):
    dic = {'A': '00', 'C': '01', 'G': '10', 'T': '11'}
    to_base_str = ''.join([dic[bases[n]] for n in range(len(bases))])
    return to_base_str

def Encoding_R0_B3(seq):
    s = ''.join(seq)
    new_seq = ["A"]  
    for ch in s:
        prev = new_seq[-1]   
        if prev == "A":
            if ch == "0":
                new_seq.append("C")
            elif ch == "1":
                new_seq.append("G")
            elif ch == "2":
                new_seq.append("T")
        elif prev == "C":
            if ch == "0":
                new_seq.append("G")
            elif ch == "1":
                new_seq.append("T")
            elif ch == "2":
                new_seq.append("A")
        elif prev == "G":
            if ch == "0":
                new_seq.append("T")
            elif ch == "1":
                new_seq.append("A")
            elif ch == "2":
                new_seq.append("C")
        elif prev == "T":
            if ch == "0":
                new_seq.append("A")
            elif ch == "1":
                new_seq.append("C")
            elif ch == "2":
                new_seq.append("G")
    return ''.join(new_seq)


def Decoding_R0_B3(data):
    out = []
    for i in range(1, len(data)):
        prev, curr = data[i-1], data[i]
        if prev == "A":
            if curr == "C":
                out.append("0")
            elif curr == "G":
                out.append("1")
            elif curr == "T":
                out.append("2")
        elif prev == "C":
            if curr == "G":
                out.append("0")
            elif curr == "T":
                out.append("1")
            elif curr == "A":
                out.append("2")
        elif prev == "G":
            if curr == "T":
                out.append("0")
            elif curr == "A":
                out.append("1")
            elif curr == "C":
                out.append("2")
        elif prev == "T":
            if curr == "A":
                out.append("0")
            elif curr == "C":
                out.append("1")
            elif curr == "G":
                out.append("2")
    return ''.join(out)


def Encoding_Rinf_B4(seq):
    s = ''.join(seq)  
    new_seq = ["A"]  
    for ch in s:
        prev = new_seq[-1]  
        if prev == "A":
            if ch == "0":
                new_seq.append("T")
            elif ch == "1":
                new_seq.append("A")
            elif ch == "2":
                new_seq.append("G")
            elif ch == "3":
                new_seq.append("C")
        elif prev == "C":
            if ch == "0":
                new_seq.append("A")
            elif ch == "1":
                new_seq.append("G")
            elif ch == "2":
                new_seq.append("C")
            elif ch == "3":
                new_seq.append("T")
        elif prev == "G":
            if ch == "0":
                new_seq.append("C")
            elif ch == "1":
                new_seq.append("A")
            elif ch == "2":
                new_seq.append("G")
            elif ch == "3":
                new_seq.append("T")
        elif prev == "T":
            if ch == "0":
                new_seq.append("G")
            elif ch == "1":
                new_seq.append("T")
            elif ch == "2":
                new_seq.append("C")
            elif ch == "3":
                new_seq.append("A")
    return ''.join(new_seq)


def Decoding_Rinf_B4(data):
    out = []
    for i in range(1, len(data)):
        prev, curr = data[i-1], data[i]
        if prev == "A":
            if curr == "T":
                out.append("0")
            elif curr == "A":
                out.append("1")
            elif curr == "G":
                out.append("2")
            elif curr == "C":
                out.append("3")
        elif prev == "C":
            if curr == "A":
                out.append("0")
            elif curr == "G":
                out.append("1")
            elif curr == "C":
                out.append("2")
            elif curr == "T":
                out.append("3")
        elif prev == "G":
            if curr == "C":
                out.append("0")
            elif curr == "A":
                out.append("1")
            elif curr == "G":
                out.append("2")
            elif curr == "T":
                out.append("3")
        elif prev == "T":
            if curr == "G":
                out.append("0")
            elif curr == "T":
                out.append("1")
            elif curr == "C":
                out.append("2")
            elif curr == "A":
                out.append("3")
    return ''.join(out)


def Encoding_Rinf_B16(seq):
    s = ''.join(seq)
    out = ["AT"]  
    for ch in s:
        prev = out[-1]
        if prev == "AA":
            if ch == "0":
                out.append("CA")
            elif ch == "1":
                out.append("CT")
            elif ch == "2":
                out.append("CG")
            elif ch == "3":
                out.append("CC")
            elif ch == "4":
                out.append("GA")
            elif ch == "5":
                out.append("GT")
            elif ch == "6":
                out.append("GG")
            elif ch == "7":
                out.append("GC")
            elif ch == "8":
                out.append("AA")
            elif ch == "9":
                out.append("AT")
            elif ch == "a":
                out.append("AG")
            elif ch == "b":
                out.append("AC")
            elif ch == "c":
                out.append("TA")
            elif ch == "d":
                out.append("TT")
            elif ch == "e":
                out.append("TG")
            elif ch == "f":
                out.append("TC")

        elif prev == "TA":
            if ch == "0":
                out.append("TC")
            elif ch == "1":
                out.append("CA")
            elif ch == "2":
                out.append("CT")
            elif ch == "3":
                out.append("CG")
            elif ch == "4":
                out.append("CC")
            elif ch == "5":
                out.append("GA")
            elif ch == "6":
                out.append("GT")
            elif ch == "7":
                out.append("GG")
            elif ch == "8":
                out.append("GC")
            elif ch == "9":
                out.append("AA")
            elif ch == "a":
                out.append("AT")
            elif ch == "b":
                out.append("AG")
            elif ch == "c":
                out.append("AC")
            elif ch == "d":
                out.append("TA")
            elif ch == "e":
                out.append("TT")
            elif ch == "f":
                out.append("TG")

        elif prev == "GA":
            if ch == "0":
                out.append("TG")
            elif ch == "1":
                out.append("TC")
            elif ch == "2":
                out.append("CA")
            elif ch == "3":
                out.append("CT")
            elif ch == "4":
                out.append("CG")
            elif ch == "5":
                out.append("CC")
            elif ch == "6":
                out.append("GA")
            elif ch == "7":
                out.append("GT")
            elif ch == "8":
                out.append("GG")
            elif ch == "9":
                out.append("GC")
            elif ch == "a":
                out.append("AA")
            elif ch == "b":
                out.append("AT")
            elif ch == "c":
                out.append("AG")
            elif ch == "d":
                out.append("AC")
            elif ch == "e":
                out.append("TA")
            elif ch == "f":
                out.append("TT")

        elif prev == "CA":
            if ch == "0":
                out.append("TT")
            elif ch == "1":
                out.append("TG")
            elif ch == "2":
                out.append("TC")
            elif ch == "3":
                out.append("CA")
            elif ch == "4":
                out.append("CT")
            elif ch == "5":
                out.append("CG")
            elif ch == "6":
                out.append("CC")
            elif ch == "7":
                out.append("GA")
            elif ch == "8":
                out.append("GT")
            elif ch == "9":
                out.append("GG")
            elif ch == "a":
                out.append("GC")
            elif ch == "b":
                out.append("AA")
            elif ch == "c":
                out.append("AT")
            elif ch == "d":
                out.append("AG")
            elif ch == "e":
                out.append("AC")
            elif ch == "f":
                out.append("TA")

        elif prev == "AT":
            if ch == "0":
                out.append("AA")
            elif ch == "1":
                out.append("AT")
            elif ch == "2":
                out.append("AG")
            elif ch == "3":
                out.append("AC")
            elif ch == "4":
                out.append("TA")
            elif ch == "5":
                out.append("TT")
            elif ch == "6":
                out.append("TG")
            elif ch == "7":
                out.append("TC")
            elif ch == "8":
                out.append("CA")
            elif ch == "9":
                out.append("CT")
            elif ch == "a":
                out.append("CG")
            elif ch == "b":
                out.append("CC")
            elif ch == "c":
                out.append("GA")
            elif ch == "d":
                out.append("GT")
            elif ch == "e":
                out.append("GG")
            elif ch == "f":
                out.append("GC")

        elif prev == "TT":
            if ch == "0":
                out.append("GC")
            elif ch == "1":
                out.append("AA")
            elif ch == "2":
                out.append("AT")
            elif ch == "3":
                out.append("AG")
            elif ch == "4":
                out.append("AC")
            elif ch == "5":
                out.append("TA")
            elif ch == "6":
                out.append("TT")
            elif ch == "7":
                out.append("TG")
            elif ch == "8":
                out.append("TC")
            elif ch == "9":
                out.append("CA")
            elif ch == "a":
                out.append("CT")
            elif ch == "b":
                out.append("CG")
            elif ch == "c":
                out.append("CC")
            elif ch == "d":
                out.append("GA")
            elif ch == "e":
                out.append("GT")
            elif ch == "f":
                out.append("GG")

        elif prev == "GT":
            if ch == "0":
                out.append("GG")
            elif ch == "1":
                out.append("GC")
            elif ch == "2":
                out.append("AA")
            elif ch == "3":
                out.append("AT")
            elif ch == "4":
                out.append("AG")
            elif ch == "5":
                out.append("AC")
            elif ch == "6":
                out.append("TA")
            elif ch == "7":
                out.append("TT")
            elif ch == "8":
                out.append("TG")
            elif ch == "9":
                out.append("TC")
            elif ch == "a":
                out.append("CA")
            elif ch == "b":
                out.append("CT")
            elif ch == "c":
                out.append("CG")
            elif ch == "d":
                out.append("CC")
            elif ch == "e":
                out.append("GA")
            elif ch == "f":
                out.append("GT")

        elif prev == "CT":
            if ch == "0":
                out.append("GT")
            elif ch == "1":
                out.append("GG")
            elif ch == "2":
                out.append("GC")
            elif ch == "3":
                out.append("AA")
            elif ch == "4":
                out.append("AT")
            elif ch == "5":
                out.append("AG")
            elif ch == "6":
                out.append("AC")
            elif ch == "7":
                out.append("TA")
            elif ch == "8":
                out.append("TT")
            elif ch == "9":
                out.append("TG")
            elif ch == "a":
                out.append("TC")
            elif ch == "b":
                out.append("CA")
            elif ch == "c":
                out.append("CT")
            elif ch == "d":
                out.append("CG")
            elif ch == "e":
                out.append("CC")
            elif ch == "f":
                out.append("GA")

        elif prev == "AG":
            if ch == "0":
                out.append("TA")
            elif ch == "1":
                out.append("TT")
            elif ch == "2":
                out.append("TG")
            elif ch == "3":
                out.append("TC")
            elif ch == "4":
                out.append("AA")
            elif ch == "5":
                out.append("AT")
            elif ch == "6":
                out.append("AG")
            elif ch == "7":
                out.append("AC")
            elif ch == "8":
                out.append("GA")
            elif ch == "9":
                out.append("GT")
            elif ch == "a":
                out.append("GG")
            elif ch == "b":
                out.append("GC")
            elif ch == "c":
                out.append("CA")
            elif ch == "d":
                out.append("CT")
            elif ch == "e":
                out.append("CG")
            elif ch == "f":
                out.append("CC")

        elif prev == "TG":
            if ch == "0":
                out.append("CC")
            elif ch == "1":
                out.append("TA")
            elif ch == "2":
                out.append("TT")
            elif ch == "3":
                out.append("TG")
            elif ch == "4":
                out.append("TC")
            elif ch == "5":
                out.append("AA")
            elif ch == "6":
                out.append("AT")
            elif ch == "7":
                out.append("AG")
            elif ch == "8":
                out.append("AC")
            elif ch == "9":
                out.append("GA")
            elif ch == "a":
                out.append("GT")
            elif ch == "b":
                out.append("GG")
            elif ch == "c":
                out.append("GC")
            elif ch == "d":
                out.append("CA")
            elif ch == "e":
                out.append("CT")
            elif ch == "f":
                out.append("CG")

        elif prev == "GG":
            if ch == "0":
                out.append("CG")
            elif ch == "1":
                out.append("CC")
            elif ch == "2":
                out.append("TA")
            elif ch == "3":
                out.append("TT")
            elif ch == "4":
                out.append("TG")
            elif ch == "5":
                out.append("TC")
            elif ch == "6":
                out.append("AA")
            elif ch == "7":
                out.append("AT")
            elif ch == "8":
                out.append("AG")
            elif ch == "9":
                out.append("AC")
            elif ch == "a":
                out.append("GA")
            elif ch == "b":
                out.append("GT")
            elif ch == "c":
                out.append("GG")
            elif ch == "d":
                out.append("GC")
            elif ch == "e":
                out.append("CA")
            elif ch == "f":
                out.append("CT")

        elif prev == "CG":
            if ch == "0":
                out.append("CT")
            elif ch == "1":
                out.append("CG")
            elif ch == "2":
                out.append("CC")
            elif ch == "3":
                out.append("TA")
            elif ch == "4":
                out.append("TT")
            elif ch == "5":
                out.append("TG")
            elif ch == "6":
                out.append("TC")
            elif ch == "7":
                out.append("AA")
            elif ch == "8":
                out.append("AT")
            elif ch == "9":
                out.append("AG")
            elif ch == "a":
                out.append("AC")
            elif ch == "b":
                out.append("GA")
            elif ch == "c":
                out.append("GT")
            elif ch == "d":
                out.append("GG")
            elif ch == "e":
                out.append("GC")
            elif ch == "f":
                out.append("CA")

        elif prev == "AC":
            if ch == "0":
                out.append("GA")
            elif ch == "1":
                out.append("GT")
            elif ch == "2":
                out.append("GG")
            elif ch == "3":
                out.append("GC")
            elif ch == "4":
                out.append("CA")
            elif ch == "5":
                out.append("CT")
            elif ch == "6":
                out.append("CG")
            elif ch == "7":
                out.append("CC")
            elif ch == "8":
                out.append("TA")
            elif ch == "9":
                out.append("TT")
            elif ch == "a":
                out.append("TG")
            elif ch == "b":
                out.append("TC")
            elif ch == "c":
                out.append("AA")
            elif ch == "d":
                out.append("AT")
            elif ch == "e":
                out.append("AG")
            elif ch == "f":
                out.append("AC")

        elif prev == "TC":
            if ch == "0":
                out.append("AC")
            elif ch == "1":
                out.append("GA")
            elif ch == "2":
                out.append("GT")
            elif ch == "3":
                out.append("GG")
            elif ch == "4":
                out.append("GC")
            elif ch == "5":
                out.append("CA")
            elif ch == "6":
                out.append("CT")
            elif ch == "7":
                out.append("CG")
            elif ch == "8":
                out.append("CC")
            elif ch == "9":
                out.append("TA")
            elif ch == "a":
                out.append("TT")
            elif ch == "b":
                out.append("TG")
            elif ch == "c":
                out.append("TC")
            elif ch == "d":
                out.append("AA")
            elif ch == "e":
                out.append("AT")
            elif ch == "f":
                out.append("AG")

        elif prev == "GC":
            if ch == "0":
                out.append("AG")
            elif ch == "1":
                out.append("AC")
            elif ch == "2":
                out.append("GA")
            elif ch == "3":
                out.append("GT")
            elif ch == "4":
                out.append("GG")
            elif ch == "5":
                out.append("GC")
            elif ch == "6":
                out.append("CA")
            elif ch == "7":
                out.append("CT")
            elif ch == "8":
                out.append("CG")
            elif ch == "9":
                out.append("CC")
            elif ch == "a":
                out.append("TA")
            elif ch == "b":
                out.append("TT")
            elif ch == "c":
                out.append("TG")
            elif ch == "d":
                out.append("TC")
            elif ch == "e":
                out.append("AA")
            elif ch == "f":
                out.append("AT")

        elif prev == "CC":
            if ch == "0":
                out.append("AT")
            elif ch == "1":
                out.append("AG")
            elif ch == "2":
                out.append("AC")
            elif ch == "3":
                out.append("GA")
            elif ch == "4":
                out.append("GT")
            elif ch == "5":
                out.append("GG")
            elif ch == "6":
                out.append("GC")
            elif ch == "7":
                out.append("CA")
            elif ch == "8":
                out.append("CT")
            elif ch == "9":
                out.append("CG")
            elif ch == "a":
                out.append("CC")
            elif ch == "b":
                out.append("TA")
            elif ch == "c":
                out.append("TT")
            elif ch == "d":
                out.append("TG")
            elif ch == "e":
                out.append("TC")
            elif ch == "f":
                out.append("AA")
    return ''.join(out)


def Decoding_Rinf_B16(data):
    seq = [data[i:i+2] for i in range(0, len(data), 2)]
    new_seq = []
    for m in range(len(seq) - 1):
        n = m + 1
        if seq[m] == "AA":
            if seq[n] == "CA":
                new_seq.append("0")
            elif seq[n] == "CT":
                new_seq.append("1")
            elif seq[n] == "CG":
                new_seq.append("2")
            elif seq[n] == "CC":
                new_seq.append("3")
            elif seq[n] == "GA":
                new_seq.append("4")
            elif seq[n] == "GT":
                new_seq.append("5")
            elif seq[n] == "GG":
                new_seq.append("6")
            elif seq[n] == "GC":
                new_seq.append("7")
            elif seq[n] == "AA":
                new_seq.append("8")
            elif seq[n] == "AT":
                new_seq.append("9")
            elif seq[n] == "AG":
                new_seq.append("a")
            elif seq[n] == "AC":
                new_seq.append("b")
            elif seq[n] == "TA":
                new_seq.append("c")
            elif seq[n] == "TT":
                new_seq.append("d")
            elif seq[n] == "TG":
                new_seq.append("e")
            elif seq[n] == "TC":
                new_seq.append("f")

        elif seq[m] == "TA":
            if seq[n] == "TC":
                new_seq.append("0")
            elif seq[n] == "CA":
                new_seq.append("1")
            elif seq[n] == "CT":
                new_seq.append("2")
            elif seq[n] == "CG":
                new_seq.append("3")
            elif seq[n] == "CC":
                new_seq.append("4")
            elif seq[n] == "GA":
                new_seq.append("5")
            elif seq[n] == "GT":
                new_seq.append("6")
            elif seq[n] == "GG":
                new_seq.append("7")
            elif seq[n] == "GC":
                new_seq.append("8")
            elif seq[n] == "AA":
                new_seq.append("9")
            elif seq[n] == "AT":
                new_seq.append("a")
            elif seq[n] == "AG":
                new_seq.append("b")
            elif seq[n] == "AC":
                new_seq.append("c")
            elif seq[n] == "TA":
                new_seq.append("d")
            elif seq[n] == "TT":
                new_seq.append("e")
            elif seq[n] == "TG":
                new_seq.append("f")

        elif seq[m] == "GA":
            if seq[n] == "TG":
                new_seq.append("0")
            elif seq[n] == "TC":
                new_seq.append("1")
            elif seq[n] == "CA":
                new_seq.append("2")
            elif seq[n] == "CT":
                new_seq.append("3")
            elif seq[n] == "CG":
                new_seq.append("4")
            elif seq[n] == "CC":
                new_seq.append("5")
            elif seq[n] == "GA":
                new_seq.append("6")
            elif seq[n] == "GT":
                new_seq.append("7")
            elif seq[n] == "GG":
                new_seq.append("8")
            elif seq[n] == "GC":
                new_seq.append("9")
            elif seq[n] == "AA":
                new_seq.append("a")
            elif seq[n] == "AT":
                new_seq.append("b")
            elif seq[n] == "AG":
                new_seq.append("c")
            elif seq[n] == "AC":
                new_seq.append("d")
            elif seq[n] == "TA":
                new_seq.append("e")
            elif seq[n] == "TT":
                new_seq.append("f")

        elif seq[m] == "CA":
            if seq[n] == "TT":
                new_seq.append("0")
            elif seq[n] == "TG":
                new_seq.append("1")
            elif seq[n] == "TC":
                new_seq.append("2")
            elif seq[n] == "CA":
                new_seq.append("3")
            elif seq[n] == "CT":
                new_seq.append("4")
            elif seq[n] == "CG":
                new_seq.append("5")
            elif seq[n] == "CC":
                new_seq.append("6")
            elif seq[n] == "GA":
                new_seq.append("7")
            elif seq[n] == "GT":
                new_seq.append("8")
            elif seq[n] == "GG":
                new_seq.append("9")
            elif seq[n] == "GC":
                new_seq.append("a")
            elif seq[n] == "AA":
                new_seq.append("b")
            elif seq[n] == "AT":
                new_seq.append("c")
            elif seq[n] == "AG":
                new_seq.append("d")
            elif seq[n] == "AC":
                new_seq.append("e")
            elif seq[n] == "TA":
                new_seq.append("f")

        elif seq[m] == "AT":
            if seq[n] == "AA":
                new_seq.append("0")
            elif seq[n] == "AT":
                new_seq.append("1")
            elif seq[n] == "AG":
                new_seq.append("2")
            elif seq[n] == "AC":
                new_seq.append("3")
            elif seq[n] == "TA":
                new_seq.append("4")
            elif seq[n] == "TT":
                new_seq.append("5")
            elif seq[n] == "TG":
                new_seq.append("6")
            elif seq[n] == "TC":
                new_seq.append("7")
            elif seq[n] == "CA":
                new_seq.append("8")
            elif seq[n] == "CT":
                new_seq.append("9")
            elif seq[n] == "CG":
                new_seq.append("a")
            elif seq[n] == "CC":
                new_seq.append("b")
            elif seq[n] == "GA":
                new_seq.append("c")
            elif seq[n] == "GT":
                new_seq.append("d")
            elif seq[n] == "GG":
                new_seq.append("e")
            elif seq[n] == "GC":
                new_seq.append("f")

        elif seq[m] == "TT":
            if seq[n] == "GC":
                new_seq.append("0")
            elif seq[n] == "AA":
                new_seq.append("1")
            elif seq[n] == "AT":
                new_seq.append("2")
            elif seq[n] == "AG":
                new_seq.append("3")
            elif seq[n] == "AC":
                new_seq.append("4")
            elif seq[n] == "TA":
                new_seq.append("5")
            elif seq[n] == "TT":
                new_seq.append("6")
            elif seq[n] == "TG":
                new_seq.append("7")
            elif seq[n] == "TC":
                new_seq.append("8")
            elif seq[n] == "CA":
                new_seq.append("9")
            elif seq[n] == "CT":
                new_seq.append("a")
            elif seq[n] == "CG":
                new_seq.append("b")
            elif seq[n] == "CC":
                new_seq.append("c")
            elif seq[n] == "GA":
                new_seq.append("d")
            elif seq[n] == "GT":
                new_seq.append("e")
            elif seq[n] == "GG":
                new_seq.append("f")

        elif seq[m] == "GT":
            if seq[n] == "GG":
                new_seq.append("0")
            elif seq[n] == "GC":
                new_seq.append("1")
            elif seq[n] == "AA":
                new_seq.append("2")
            elif seq[n] == "AT":
                new_seq.append("3")
            elif seq[n] == "AG":
                new_seq.append("4")
            elif seq[n] == "AC":
                new_seq.append("5")
            elif seq[n] == "TA":
                new_seq.append("6")
            elif seq[n] == "TT":
                new_seq.append("7")
            elif seq[n] == "TG":
                new_seq.append("8")
            elif seq[n] == "TC":
                new_seq.append("9")
            elif seq[n] == "CA":
                new_seq.append("a")
            elif seq[n] == "CT":
                new_seq.append("b")
            elif seq[n] == "CG":
                new_seq.append("c")
            elif seq[n] == "CC":
                new_seq.append("d")
            elif seq[n] == "GA":
                new_seq.append("e")
            elif seq[n] == "GT":
                new_seq.append("f")

        elif seq[m] == "CT":
            if seq[n] == "GT":
                new_seq.append("0")
            elif seq[n] == "GG":
                new_seq.append("1")
            elif seq[n] == "GC":
                new_seq.append("2")
            elif seq[n] == "AA":
                new_seq.append("3")
            elif seq[n] == "AT":
                new_seq.append("4")
            elif seq[n] == "AG":
                new_seq.append("5")
            elif seq[n] == "AC":
                new_seq.append("6")
            elif seq[n] == "TA":
                new_seq.append("7")
            elif seq[n] == "TT":
                new_seq.append("8")
            elif seq[n] == "TG":
                new_seq.append("9")
            elif seq[n] == "TC":
                new_seq.append("a")
            elif seq[n] == "CA":
                new_seq.append("b")
            elif seq[n] == "CT":
                new_seq.append("c")
            elif seq[n] == "CG":
                new_seq.append("d")
            elif seq[n] == "CC":
                new_seq.append("e")
            elif seq[n] == "GA":
                new_seq.append("f")

        elif seq[m] == "AG":
            if seq[n] == "TA":
                new_seq.append("0")
            elif seq[n] == "TT":
                new_seq.append("1")
            elif seq[n] == "TG":
                new_seq.append("2")
            elif seq[n] == "TC":
                new_seq.append("3")
            elif seq[n] == "AA":
                new_seq.append("4")
            elif seq[n] == "AT":
                new_seq.append("5")
            elif seq[n] == "AG":
                new_seq.append("6")
            elif seq[n] == "AC":
                new_seq.append("7")
            elif seq[n] == "GA":
                new_seq.append("8")
            elif seq[n] == "GT":
                new_seq.append("9")
            elif seq[n] == "GG":
                new_seq.append("a")
            elif seq[n] == "GC":
                new_seq.append("b")
            elif seq[n] == "CA":
                new_seq.append("c")
            elif seq[n] == "CT":
                new_seq.append("d")
            elif seq[n] == "CG":
                new_seq.append("e")
            elif seq[n] == "CC":
                new_seq.append("f")

        elif seq[m] == "TG":
            if seq[n] == "CC":
                new_seq.append("0")
            elif seq[n] == "TA":
                new_seq.append("1")
            elif seq[n] == "TT":
                new_seq.append("2")
            elif seq[n] == "TG":
                new_seq.append("3")
            elif seq[n] == "TC":
                new_seq.append("4")
            elif seq[n] == "AA":
                new_seq.append("5")
            elif seq[n] == "AT":
                new_seq.append("6")
            elif seq[n] == "AG":
                new_seq.append("7")
            elif seq[n] == "AC":
                new_seq.append("8")
            elif seq[n] == "GA":
                new_seq.append("9")
            elif seq[n] == "GT":
                new_seq.append("a")
            elif seq[n] == "GG":
                new_seq.append("b")
            elif seq[n] == "GC":
                new_seq.append("c")
            elif seq[n] == "CA":
                new_seq.append("d")
            elif seq[n] == "CT":
                new_seq.append("e")
            elif seq[n] == "CG":
                new_seq.append("f")

        elif seq[m] == "GG":
            if seq[n] == "CG":
                new_seq.append("0")
            elif seq[n] == "CC":
                new_seq.append("1")
            elif seq[n] == "TA":
                new_seq.append("2")
            elif seq[n] == "TT":
                new_seq.append("3")
            elif seq[n] == "TG":
                new_seq.append("4")
            elif seq[n] == "TC":
                new_seq.append("5")
            elif seq[n] == "AA":
                new_seq.append("6")
            elif seq[n] == "AT":
                new_seq.append("7")
            elif seq[n] == "AG":
                new_seq.append("8")
            elif seq[n] == "AC":
                new_seq.append("9")
            elif seq[n] == "GA":
                new_seq.append("a")
            elif seq[n] == "GT":
                new_seq.append("b")
            elif seq[n] == "GG":
                new_seq.append("c")
            elif seq[n] == "GC":
                new_seq.append("d")
            elif seq[n] == "CA":
                new_seq.append("e")
            elif seq[n] == "CT":
                new_seq.append("f")

        elif seq[m] == "CG":
            if seq[n] == "CT":
                new_seq.append("0")
            elif seq[n] == "CG":
                new_seq.append("1")
            elif seq[n] == "CC":
                new_seq.append("2")
            elif seq[n] == "TA":
                new_seq.append("3")
            elif seq[n] == "TT":
                new_seq.append("4")
            elif seq[n] == "TG":
                new_seq.append("5")
            elif seq[n] == "TC":
                new_seq.append("6")
            elif seq[n] == "AA":
                new_seq.append("7")
            elif seq[n] == "AT":
                new_seq.append("8")
            elif seq[n] == "AG":
                new_seq.append("9")
            elif seq[n] == "AC":
                new_seq.append("a")
            elif seq[n] == "GA":
                new_seq.append("b")
            elif seq[n] == "GT":
                new_seq.append("c")
            elif seq[n] == "GG":
                new_seq.append("d")
            elif seq[n] == "GC":
                new_seq.append("e")
            elif seq[n] == "CA":
                new_seq.append("f")

        elif seq[m] == "AC":
            if seq[n] == "GA":
                new_seq.append("0")
            elif seq[n] == "GT":
                new_seq.append("1")
            elif seq[n] == "GG":
                new_seq.append("2")
            elif seq[n] == "GC":
                new_seq.append("3")
            elif seq[n] == "CA":
                new_seq.append("4")
            elif seq[n] == "CT":
                new_seq.append("5")
            elif seq[n] == "CG":
                new_seq.append("6")
            elif seq[n] == "CC":
                new_seq.append("7")
            elif seq[n] == "TA":
                new_seq.append("8")
            elif seq[n] == "TT":
                new_seq.append("9")
            elif seq[n] == "TG":
                new_seq.append("a")
            elif seq[n] == "TC":
                new_seq.append("b")
            elif seq[n] == "AA":
                new_seq.append("c")
            elif seq[n] == "AT":
                new_seq.append("d")
            elif seq[n] == "AG":
                new_seq.append("e")
            elif seq[n] == "AC":
                new_seq.append("f")

        elif seq[m] == "TC":
            if seq[n] == "AC":
                new_seq.append("0")
            elif seq[n] == "GA":
                new_seq.append("1")
            elif seq[n] == "GT":
                new_seq.append("2")
            elif seq[n] == "GG":
                new_seq.append("3")
            elif seq[n] == "GC":
                new_seq.append("4")
            elif seq[n] == "CA":
                new_seq.append("5")
            elif seq[n] == "CT":
                new_seq.append("6")
            elif seq[n] == "CG":
                new_seq.append("7")
            elif seq[n] == "CC":
                new_seq.append("8")
            elif seq[n] == "TA":
                new_seq.append("9")
            elif seq[n] == "TT":
                new_seq.append("a")
            elif seq[n] == "TG":
                new_seq.append("b")
            elif seq[n] == "TC":
                new_seq.append("c")
            elif seq[n] == "AA":
                new_seq.append("d")
            elif seq[n] == "AT":
                new_seq.append("e")
            elif seq[n] == "AG":
                new_seq.append("f")

        elif seq[m] == "GC":
            if seq[n] == "AG":
                new_seq.append("0")
            elif seq[n] == "AC":
                new_seq.append("1")
            elif seq[n] == "GA":
                new_seq.append("2")
            elif seq[n] == "GT":
                new_seq.append("3")
            elif seq[n] == "GG":
                new_seq.append("4")
            elif seq[n] == "GC":
                new_seq.append("5")
            elif seq[n] == "CA":
                new_seq.append("6")
            elif seq[n] == "CT":
                new_seq.append("7")
            elif seq[n] == "CG":
                new_seq.append("8")
            elif seq[n] == "CC":
                new_seq.append("9")
            elif seq[n] == "TA":
                new_seq.append("a")
            elif seq[n] == "TT":
                new_seq.append("b")
            elif seq[n] == "TG":
                new_seq.append("c")
            elif seq[n] == "TC":
                new_seq.append("d")
            elif seq[n] == "AA":
                new_seq.append("e")
            elif seq[n] == "AT":
                new_seq.append("f")

        elif seq[m] == "CC":
            if seq[n] == "AT":
                new_seq.append("0")
            elif seq[n] == "AG":
                new_seq.append("1")
            elif seq[n] == "AC":
                new_seq.append("2")
            elif seq[n] == "GA":
                new_seq.append("3")
            elif seq[n] == "GT":
                new_seq.append("4")
            elif seq[n] == "GG":
                new_seq.append("5")
            elif seq[n] == "GC":
                new_seq.append("6")
            elif seq[n] == "CA":
                new_seq.append("7")
            elif seq[n] == "CT":
                new_seq.append("8")
            elif seq[n] == "CG":
                new_seq.append("9")
            elif seq[n] == "CC":
                new_seq.append("a")
            elif seq[n] == "TA":
                new_seq.append("b")
            elif seq[n] == "TT":
                new_seq.append("c")
            elif seq[n] == "TG":
                new_seq.append("d")
            elif seq[n] == "TC":
                new_seq.append("e")
            elif seq[n] == "AA":
                new_seq.append("f")
    return ''.join(new_seq)


def Encoding_R2_B15(seq):
    s = ''.join(seq)
    out = ["AT"] 
    for ch in s:
        prev = out[-1]
        if prev == "AA":
            if ch == "0":
                out.append("AT")
            elif ch == "1":
                out.append("AG")
            elif ch == "2":
                out.append("AC")
            elif ch == "3":
                out.append("TA")
            elif ch == "4":
                out.append("TT")
            elif ch == "5":
                out.append("TG")
            elif ch == "6":
                out.append("TC")
            elif ch == "7":
                out.append("GA")
            elif ch == "8":
                out.append("GT")
            elif ch == "9":
                out.append("GG")
            elif ch == "a":
                out.append("GC")
            elif ch == "b":
                out.append("CA")
            elif ch == "c":
                out.append("CT")
            elif ch == "d":
                out.append("CG")
            elif ch == "e":
                out.append("CC")

        elif prev == "TA":
            if ch == "0":
                out.append("CC")
            elif ch == "1":
                out.append("AT")
            elif ch == "2":
                out.append("AG")
            elif ch == "3":
                out.append("AC")
            elif ch == "4":
                out.append("TA")
            elif ch == "5":
                out.append("TT")
            elif ch == "6":
                out.append("TG")
            elif ch == "7":
                out.append("TC")
            elif ch == "8":
                out.append("GA")
            elif ch == "9":
                out.append("GT")
            elif ch == "a":
                out.append("GG")
            elif ch == "b":
                out.append("GC")
            elif ch == "c":
                out.append("CA")
            elif ch == "d":
                out.append("CT")
            elif ch == "e":
                out.append("CG")

        elif prev == "GA":
            if ch == "0":
                out.append("CG")
            elif ch == "1":
                out.append("CC")
            elif ch == "2":
                out.append("AT")
            elif ch == "3":
                out.append("AG")
            elif ch == "4":
                out.append("AC")
            elif ch == "5":
                out.append("TA")
            elif ch == "6":
                out.append("TT")
            elif ch == "7":
                out.append("TG")
            elif ch == "8":
                out.append("TC")
            elif ch == "9":
                out.append("GA")
            elif ch == "a":
                out.append("GT")
            elif ch == "b":
                out.append("GG")
            elif ch == "c":
                out.append("GC")
            elif ch == "d":
                out.append("CA")
            elif ch == "e":
                out.append("CT")

        elif prev == "CA":
            if ch == "0":
                out.append("CT")
            elif ch == "1":
                out.append("CG")
            elif ch == "2":
                out.append("CC")
            elif ch == "3":
                out.append("AT")
            elif ch == "4":
                out.append("AG")
            elif ch == "5":
                out.append("AC")
            elif ch == "6":
                out.append("TA")
            elif ch == "7":
                out.append("TT")
            elif ch == "8":
                out.append("TG")
            elif ch == "9":
                out.append("TC")
            elif ch == "a":
                out.append("GA")
            elif ch == "b":
                out.append("GT")
            elif ch == "c":
                out.append("GG")
            elif ch == "d":
                out.append("GC")
            elif ch == "e":
                out.append("CA")

        elif prev == "AT":
            if ch == "0":
                out.append("TA")
            elif ch == "1":
                out.append("TG")
            elif ch == "2":
                out.append("TC")
            elif ch == "3":
                out.append("GA")
            elif ch == "4":
                out.append("GT")
            elif ch == "5":
                out.append("GG")
            elif ch == "6":
                out.append("GC")
            elif ch == "7":
                out.append("CA")
            elif ch == "8":
                out.append("CT")
            elif ch == "9":
                out.append("CG")
            elif ch == "a":
                out.append("CC")
            elif ch == "b":
                out.append("AA")
            elif ch == "c":
                out.append("AT")
            elif ch == "d":
                out.append("AG")
            elif ch == "e":
                out.append("AC")

        elif prev == "TT":
            if ch == "0":
                out.append("AC")
            elif ch == "1":
                out.append("TA")
            elif ch == "2":
                out.append("TG")
            elif ch == "3":
                out.append("TC")
            elif ch == "4":
                out.append("GA")
            elif ch == "5":
                out.append("GT")
            elif ch == "6":
                out.append("GG")
            elif ch == "7":
                out.append("GC")
            elif ch == "8":
                out.append("CA")
            elif ch == "9":
                out.append("CT")
            elif ch == "a":
                out.append("CG")
            elif ch == "b":
                out.append("CC")
            elif ch == "c":
                out.append("AA")
            elif ch == "d":
                out.append("AT")
            elif ch == "e":
                out.append("AG")

        elif prev == "GT":
            if ch == "0":
                out.append("AG")
            elif ch == "1":
                out.append("AC")
            elif ch == "2":
                out.append("TA")
            elif ch == "3":
                out.append("TG")
            elif ch == "4":
                out.append("TC")
            elif ch == "5":
                out.append("GA")
            elif ch == "6":
                out.append("GT")
            elif ch == "7":
                out.append("GG")
            elif ch == "8":
                out.append("GC")
            elif ch == "9":
                out.append("CA")
            elif ch == "a":
                out.append("CT")
            elif ch == "b":
                out.append("CG")
            elif ch == "c":
                out.append("CC")
            elif ch == "d":
                out.append("AA")
            elif ch == "e":
                out.append("AT")

        elif prev == "CT":
            if ch == "0":
                out.append("AT")
            elif ch == "1":
                out.append("AG")
            elif ch == "2":
                out.append("AC")
            elif ch == "3":
                out.append("TA")
            elif ch == "4":
                out.append("TG")
            elif ch == "5":
                out.append("TC")
            elif ch == "6":
                out.append("GA")
            elif ch == "7":
                out.append("GT")
            elif ch == "8":
                out.append("GG")
            elif ch == "9":
                out.append("GC")
            elif ch == "a":
                out.append("CA")
            elif ch == "b":
                out.append("CT")
            elif ch == "c":
                out.append("CG")
            elif ch == "d":
                out.append("CC")
            elif ch == "e":
                out.append("AA")

        elif prev == "AG":
            if ch == "0":
                out.append("CA")
            elif ch == "1":
                out.append("CT")
            elif ch == "2":
                out.append("CG")
            elif ch == "3":
                out.append("CC")
            elif ch == "4":
                out.append("AA")
            elif ch == "5":
                out.append("AT")
            elif ch == "6":
                out.append("AG")
            elif ch == "7":
                out.append("AC")
            elif ch == "8":
                out.append("TA")
            elif ch == "9":
                out.append("TT")
            elif ch == "a":
                out.append("TG")
            elif ch == "b":
                out.append("TC")
            elif ch == "c":
                out.append("GA")
            elif ch == "d":
                out.append("GT")
            elif ch == "e":
                out.append("GC")

        elif prev == "TG":
            if ch == "0":
                out.append("GC")
            elif ch == "1":
                out.append("CA")
            elif ch == "2":
                out.append("CT")
            elif ch == "3":
                out.append("CG")
            elif ch == "4":
                out.append("CC")
            elif ch == "5":
                out.append("AA")
            elif ch == "6":
                out.append("AT")
            elif ch == "7":
                out.append("AG")
            elif ch == "8":
                out.append("AC")
            elif ch == "9":
                out.append("TA")
            elif ch == "a":
                out.append("TT")
            elif ch == "b":
                out.append("TG")
            elif ch == "c":
                out.append("TC")
            elif ch == "d":
                out.append("GA")
            elif ch == "e":
                out.append("GT")

        elif prev == "GG":
            if ch == "0":
                out.append("GT")
            elif ch == "1":
                out.append("GC")
            elif ch == "2":
                out.append("CA")
            elif ch == "3":
                out.append("CT")
            elif ch == "4":
                out.append("CG")
            elif ch == "5":
                out.append("CC")
            elif ch == "6":
                out.append("AA")
            elif ch == "7":
                out.append("AT")
            elif ch == "8":
                out.append("AG")
            elif ch == "9":
                out.append("AC")
            elif ch == "a":
                out.append("TA")
            elif ch == "b":
                out.append("TT")
            elif ch == "c":
                out.append("TG")
            elif ch == "d":
                out.append("TC")
            elif ch == "e":
                out.append("GA")

        elif prev == "CG":
            if ch == "0":
                out.append("GA")
            elif ch == "1":
                out.append("GT")
            elif ch == "2":
                out.append("GC")
            elif ch == "3":
                out.append("CA")
            elif ch == "4":
                out.append("CT")
            elif ch == "5":
                out.append("CG")
            elif ch == "6":
                out.append("CC")
            elif ch == "7":
                out.append("AA")
            elif ch == "8":
                out.append("AT")
            elif ch == "9":
                out.append("AG")
            elif ch == "a":
                out.append("AC")
            elif ch == "b":
                out.append("TA")
            elif ch == "c":
                out.append("TT")
            elif ch == "d":
                out.append("TG")
            elif ch == "e":
                out.append("TC")

        elif prev == "AC":
            if ch == "0":
                out.append("GA")
            elif ch == "1":
                out.append("GT")
            elif ch == "2":
                out.append("GG")
            elif ch == "3":
                out.append("GC")
            elif ch == "4":
                out.append("CA")
            elif ch == "5":
                out.append("CT")
            elif ch == "6":
                out.append("CG")
            elif ch == "7":
                out.append("AA")
            elif ch == "8":
                out.append("AT")
            elif ch == "9":
                out.append("AG")
            elif ch == "a":
                out.append("AC")
            elif ch == "b":
                out.append("TA")
            elif ch == "c":
                out.append("TT")
            elif ch == "d":
                out.append("TG")
            elif ch == "e":
                out.append("TC")

        elif prev == "TC":
            if ch == "0":
                out.append("TC")
            elif ch == "1":
                out.append("GA")
            elif ch == "2":
                out.append("GT")
            elif ch == "3":
                out.append("GG")
            elif ch == "4":
                out.append("GC")
            elif ch == "5":
                out.append("CA")
            elif ch == "6":
                out.append("CT")
            elif ch == "7":
                out.append("CG")
            elif ch == "8":
                out.append("AA")
            elif ch == "9":
                out.append("AT")
            elif ch == "a":
                out.append("AG")
            elif ch == "b":
                out.append("AC")
            elif ch == "c":
                out.append("TA")
            elif ch == "d":
                out.append("TT")
            elif ch == "e":
                out.append("TG")

        elif prev == "GC":
            if ch == "0":
                out.append("TG")
            elif ch == "1":
                out.append("TC")
            elif ch == "2":
                out.append("GA")
            elif ch == "3":
                out.append("GT")
            elif ch == "4":
                out.append("GG")
            elif ch == "5":
                out.append("GC")
            elif ch == "6":
                out.append("CA")
            elif ch == "7":
                out.append("CT")
            elif ch == "8":
                out.append("CG")
            elif ch == "9":
                out.append("AA")
            elif ch == "a":
                out.append("AT")
            elif ch == "b":
                out.append("AG")
            elif ch == "c":
                out.append("AC")
            elif ch == "d":
                out.append("TA")
            elif ch == "e":
                out.append("TT")

        elif prev == "CC":
            if ch == "0":
                out.append("TT")
            elif ch == "1":
                out.append("TG")
            elif ch == "2":
                out.append("TC")
            elif ch == "3":
                out.append("GA")
            elif ch == "4":
                out.append("GT")
            elif ch == "5":
                out.append("GG")
            elif ch == "6":
                out.append("GC")
            elif ch == "7":
                out.append("CA")
            elif ch == "8":
                out.append("CT")
            elif ch == "9":
                out.append("CG")
            elif ch == "a":
                out.append("AA")
            elif ch == "b":
                out.append("AT")
            elif ch == "c":
                out.append("AG")
            elif ch == "d":
                out.append("AC")
            elif ch == "e":
                out.append("TA")
    return ''.join(out)


def Decoding_R2_B15(data):
    seq = [data[i:i+2] for i in range(0, len(data), 2)]
    new_seq = []
    for m in range(len(seq) - 1):
        n = m + 1
        if seq[m] == "AA":
            if seq[n] == "AT":
                new_seq.append("0")
            elif seq[n] == "AG":
                new_seq.append("1")
            elif seq[n] == "AC":
                new_seq.append("2")
            elif seq[n] == "TA":
                new_seq.append("3")
            elif seq[n] == "TT":
                new_seq.append("4")
            elif seq[n] == "TG":
                new_seq.append("5")
            elif seq[n] == "TC":
                new_seq.append("6")
            elif seq[n] == "GA":
                new_seq.append("7")
            elif seq[n] == "GT":
                new_seq.append("8")
            elif seq[n] == "GG":
                new_seq.append("9")
            elif seq[n] == "GC":
                new_seq.append("a")
            elif seq[n] == "CA":
                new_seq.append("b")
            elif seq[n] == "CT":
                new_seq.append("c")
            elif seq[n] == "CG":
                new_seq.append("d")
            elif seq[n] == "CC":
                new_seq.append("e")

        elif seq[m] == "TA":
            if seq[n] == "CC":
                new_seq.append("0")
            elif seq[n] == "AT":
                new_seq.append("1")
            elif seq[n] == "AG":
                new_seq.append("2")
            elif seq[n] == "AC":
                new_seq.append("3")
            elif seq[n] == "TA":
                new_seq.append("4")
            elif seq[n] == "TT":
                new_seq.append("5")
            elif seq[n] == "TG":
                new_seq.append("6")
            elif seq[n] == "TC":
                new_seq.append("7")
            elif seq[n] == "GA":
                new_seq.append("8")
            elif seq[n] == "GT":
                new_seq.append("9")
            elif seq[n] == "GG":
                new_seq.append("a")
            elif seq[n] == "GC":
                new_seq.append("b")
            elif seq[n] == "CA":
                new_seq.append("c")
            elif seq[n] == "CT":
                new_seq.append("d")
            elif seq[n] == "CG":
                new_seq.append("e")

        elif seq[m] == "GA":
            if seq[n] == "CG":
                new_seq.append("0")
            elif seq[n] == "CC":
                new_seq.append("1")
            elif seq[n] == "AT":
                new_seq.append("2")
            elif seq[n] == "AG":
                new_seq.append("3")
            elif seq[n] == "AC":
                new_seq.append("4")
            elif seq[n] == "TA":
                new_seq.append("5")
            elif seq[n] == "TT":
                new_seq.append("6")
            elif seq[n] == "TG":
                new_seq.append("7")
            elif seq[n] == "TC":
                new_seq.append("8")
            elif seq[n] == "GA":
                new_seq.append("9")
            elif seq[n] == "GT":
                new_seq.append("a")
            elif seq[n] == "GG":
                new_seq.append("b")
            elif seq[n] == "GC":
                new_seq.append("c")
            elif seq[n] == "CA":
                new_seq.append("d")
            elif seq[n] == "CT":
                new_seq.append("e")

        elif seq[m] == "CA":
            if seq[n] == "CT":
                new_seq.append("0")
            elif seq[n] == "CG":
                new_seq.append("1")
            elif seq[n] == "CC":
                new_seq.append("2")
            elif seq[n] == "AT":
                new_seq.append("3")
            elif seq[n] == "AG":
                new_seq.append("4")
            elif seq[n] == "AC":
                new_seq.append("5")
            elif seq[n] == "TA":
                new_seq.append("6")
            elif seq[n] == "TT":
                new_seq.append("7")
            elif seq[n] == "TG":
                new_seq.append("8")
            elif seq[n] == "TC":
                new_seq.append("9")
            elif seq[n] == "GA":
                new_seq.append("a")
            elif seq[n] == "GT":
                new_seq.append("b")
            elif seq[n] == "GG":
                new_seq.append("c")
            elif seq[n] == "GC":
                new_seq.append("d")
            elif seq[n] == "CA":
                new_seq.append("e")

        elif seq[m] == "AT":
            if seq[n] == "TA":
                new_seq.append("0")
            elif seq[n] == "TG":
                new_seq.append("1")
            elif seq[n] == "TC":
                new_seq.append("2")
            elif seq[n] == "GA":
                new_seq.append("3")
            elif seq[n] == "GT":
                new_seq.append("4")
            elif seq[n] == "GG":
                new_seq.append("5")
            elif seq[n] == "GC":
                new_seq.append("6")
            elif seq[n] == "CA":
                new_seq.append("7")
            elif seq[n] == "CT":
                new_seq.append("8")
            elif seq[n] == "CG":
                new_seq.append("9")
            elif seq[n] == "CC":
                new_seq.append("a")
            elif seq[n] == "AA":
                new_seq.append("b")
            elif seq[n] == "AT":
                new_seq.append("c")
            elif seq[n] == "AG":
                new_seq.append("d")
            elif seq[n] == "AC":
                new_seq.append("e")

        elif seq[m] == "TT":
            if seq[n] == "AC":
                new_seq.append("0")
            elif seq[n] == "TA":
                new_seq.append("1")
            elif seq[n] == "TG":
                new_seq.append("2")
            elif seq[n] == "TC":
                new_seq.append("3")
            elif seq[n] == "GA":
                new_seq.append("4")
            elif seq[n] == "GT":
                new_seq.append("5")
            elif seq[n] == "GG":
                new_seq.append("6")
            elif seq[n] == "GC":
                new_seq.append("7")
            elif seq[n] == "CA":
                new_seq.append("8")
            elif seq[n] == "CT":
                new_seq.append("9")
            elif seq[n] == "CG":
                new_seq.append("a")
            elif seq[n] == "CC":
                new_seq.append("b")
            elif seq[n] == "AA":
                new_seq.append("c")
            elif seq[n] == "AT":
                new_seq.append("d")
            elif seq[n] == "AG":
                new_seq.append("e")

        elif seq[m] == "GT":
            if seq[n] == "AG":
                new_seq.append("0")
            elif seq[n] == "AC":
                new_seq.append("1")
            elif seq[n] == "TA":
                new_seq.append("2")
            elif seq[n] == "TG":
                new_seq.append("3")
            elif seq[n] == "TC":
                new_seq.append("4")
            elif seq[n] == "GA":
                new_seq.append("5")
            elif seq[n] == "GT":
                new_seq.append("6")
            elif seq[n] == "GG":
                new_seq.append("7")
            elif seq[n] == "GC":
                new_seq.append("8")
            elif seq[n] == "CA":
                new_seq.append("9")
            elif seq[n] == "CT":
                new_seq.append("a")
            elif seq[n] == "CG":
                new_seq.append("b")
            elif seq[n] == "CC":
                new_seq.append("c")
            elif seq[n] == "AA":
                new_seq.append("d")
            elif seq[n] == "AT":
                new_seq.append("e")

        elif seq[m] == "CT":
            if seq[n] == "AT":
                new_seq.append("0")
            elif seq[n] == "AG":
                new_seq.append("1")
            elif seq[n] == "AC":
                new_seq.append("2")
            elif seq[n] == "TA":
                new_seq.append("3")
            elif seq[n] == "TG":
                new_seq.append("4")
            elif seq[n] == "TC":
                new_seq.append("5")
            elif seq[n] == "GA":
                new_seq.append("6")
            elif seq[n] == "GT":
                new_seq.append("7")
            elif seq[n] == "GG":
                new_seq.append("8")
            elif seq[n] == "GC":
                new_seq.append("9")
            elif seq[n] == "CA":
                new_seq.append("a")
            elif seq[n] == "CT":
                new_seq.append("b")
            elif seq[n] == "CG":
                new_seq.append("c")
            elif seq[n] == "CC":
                new_seq.append("d")
            elif seq[n] == "AA":
                new_seq.append("e")

        elif seq[m] == "AG":
            if seq[n] == "CA":
                new_seq.append("0")
            elif seq[n] == "CT":
                new_seq.append("1")
            elif seq[n] == "CG":
                new_seq.append("2")
            elif seq[n] == "CC":
                new_seq.append("3")
            elif seq[n] == "AA":
                new_seq.append("4")
            elif seq[n] == "AT":
                new_seq.append("5")
            elif seq[n] == "AG":
                new_seq.append("6")
            elif seq[n] == "AC":
                new_seq.append("7")
            elif seq[n] == "TA":
                new_seq.append("8")
            elif seq[n] == "TT":
                new_seq.append("9")
            elif seq[n] == "TG":
                new_seq.append("a")
            elif seq[n] == "TC":
                new_seq.append("b")
            elif seq[n] == "GA":
                new_seq.append("c")
            elif seq[n] == "GT":
                new_seq.append("d")
            elif seq[n] == "GC":
                new_seq.append("e")

        elif seq[m] == "TG":
            if seq[n] == "GC":
                new_seq.append("0")
            elif seq[n] == "CA":
                new_seq.append("1")
            elif seq[n] == "CT":
                new_seq.append("2")
            elif seq[n] == "CG":
                new_seq.append("3")
            elif seq[n] == "CC":
                new_seq.append("4")
            elif seq[n] == "AA":
                new_seq.append("5")
            elif seq[n] == "AT":
                new_seq.append("6")
            elif seq[n] == "AG":
                new_seq.append("7")
            elif seq[n] == "AC":
                new_seq.append("8")
            elif seq[n] == "TA":
                new_seq.append("9")
            elif seq[n] == "TT":
                new_seq.append("a")
            elif seq[n] == "TG":
                new_seq.append("b")
            elif seq[n] == "TC":
                new_seq.append("c")
            elif seq[n] == "GA":
                new_seq.append("d")
            elif seq[n] == "GT":
                new_seq.append("e")

        elif seq[m] == "GG":
            if seq[n] == "GT":
                new_seq.append("0")
            elif seq[n] == "GC":
                new_seq.append("1")
            elif seq[n] == "CA":
                new_seq.append("2")
            elif seq[n] == "CT":
                new_seq.append("3")
            elif seq[n] == "CG":
                new_seq.append("4")
            elif seq[n] == "CC":
                new_seq.append("5")
            elif seq[n] == "AA":
                new_seq.append("6")
            elif seq[n] == "AT":
                new_seq.append("7")
            elif seq[n] == "AG":
                new_seq.append("8")
            elif seq[n] == "AC":
                new_seq.append("9")
            elif seq[n] == "TA":
                new_seq.append("a")
            elif seq[n] == "TT":
                new_seq.append("b")
            elif seq[n] == "TG":
                new_seq.append("c")
            elif seq[n] == "TC":
                new_seq.append("d")
            elif seq[n] == "GA":
                new_seq.append("e")

        elif seq[m] == "CG":
            if seq[n] == "GA":
                new_seq.append("0")
            elif seq[n] == "GT":
                new_seq.append("1")
            elif seq[n] == "GC":
                new_seq.append("2")
            elif seq[n] == "CA":
                new_seq.append("3")
            elif seq[n] == "CT":
                new_seq.append("4")
            elif seq[n] == "CG":
                new_seq.append("5")
            elif seq[n] == "CC":
                new_seq.append("6")
            elif seq[n] == "AA":
                new_seq.append("7")
            elif seq[n] == "AT":
                new_seq.append("8")
            elif seq[n] == "AG":
                new_seq.append("9")
            elif seq[n] == "AC":
                new_seq.append("a")
            elif seq[n] == "TA":
                new_seq.append("b")
            elif seq[n] == "TT":
                new_seq.append("c")
            elif seq[n] == "TG":
                new_seq.append("d")
            elif seq[n] == "TC":
                new_seq.append("e")

        elif seq[m] == "AC":
            if seq[n] == "GA":
                new_seq.append("0")
            elif seq[n] == "GT":
                new_seq.append("1")
            elif seq[n] == "GG":
                new_seq.append("2")
            elif seq[n] == "GC":
                new_seq.append("3")
            elif seq[n] == "CA":
                new_seq.append("4")
            elif seq[n] == "CT":
                new_seq.append("5")
            elif seq[n] == "CG":
                new_seq.append("6")
            elif seq[n] == "AA":
                new_seq.append("7")
            elif seq[n] == "AT":
                new_seq.append("8")
            elif seq[n] == "AG":
                new_seq.append("9")
            elif seq[n] == "AC":
                new_seq.append("a")
            elif seq[n] == "TA":
                new_seq.append("b")
            elif seq[n] == "TT":
                new_seq.append("c")
            elif seq[n] == "TG":
                new_seq.append("d")
            elif seq[n] == "TC":
                new_seq.append("e")

        elif seq[m] == "TC":
            if seq[n] == "TC":
                new_seq.append("0")
            elif seq[n] == "GA":
                new_seq.append("1")
            elif seq[n] == "GT":
                new_seq.append("2")
            elif seq[n] == "GG":
                new_seq.append("3")
            elif seq[n] == "GC":
                new_seq.append("4")
            elif seq[n] == "CA":
                new_seq.append("5")
            elif seq[n] == "CT":
                new_seq.append("6")
            elif seq[n] == "CG":
                new_seq.append("7")
            elif seq[n] == "AA":
                new_seq.append("8")
            elif seq[n] == "AT":
                new_seq.append("9")
            elif seq[n] == "AG":
                new_seq.append("a")
            elif seq[n] == "AC":
                new_seq.append("b")
            elif seq[n] == "TA":
                new_seq.append("c")
            elif seq[n] == "TT":
                new_seq.append("d")
            elif seq[n] == "TG":
                new_seq.append("e")

        elif seq[m] == "GC":
            if seq[n] == "TG":
                new_seq.append("0")
            elif seq[n] == "TC":
                new_seq.append("1")
            elif seq[n] == "GA":
                new_seq.append("2")
            elif seq[n] == "GT":
                new_seq.append("3")
            elif seq[n] == "GG":
                new_seq.append("4")
            elif seq[n] == "GC":
                new_seq.append("5")
            elif seq[n] == "CA":
                new_seq.append("6")
            elif seq[n] == "CT":
                new_seq.append("7")
            elif seq[n] == "CG":
                new_seq.append("8")
            elif seq[n] == "AA":
                new_seq.append("9")
            elif seq[n] == "AT":
                new_seq.append("a")
            elif seq[n] == "AG":
                new_seq.append("b")
            elif seq[n] == "AC":
                new_seq.append("c")
            elif seq[n] == "TA":
                new_seq.append("d")
            elif seq[n] == "TT":
                new_seq.append("e")

        elif seq[m] == "CC":
            if seq[n] == "TT":
                new_seq.append("0")
            elif seq[n] == "TG":
                new_seq.append("1")
            elif seq[n] == "TC":
                new_seq.append("2")
            elif seq[n] == "GA":
                new_seq.append("3")
            elif seq[n] == "GT":
                new_seq.append("4")
            elif seq[n] == "GG":
                new_seq.append("5")
            elif seq[n] == "GC":
                new_seq.append("6")
            elif seq[n] == "CA":
                new_seq.append("7")
            elif seq[n] == "CT":
                new_seq.append("8")
            elif seq[n] == "CG":
                new_seq.append("9")
            elif seq[n] == "AA":
                new_seq.append("a")
            elif seq[n] == "AT":
                new_seq.append("b")
            elif seq[n] == "AG":
                new_seq.append("c")
            elif seq[n] == "AC":
                new_seq.append("d")
            elif seq[n] == "TA":
                new_seq.append("e")
    return ''.join(new_seq)


def Encoding_R1_B12(seq):
    s = ''.join(seq)
    out = ["AT"]
    for ch in s:
        prev = out[-1]
        if prev == "AA":
            if ch == "0":
                out.append("CA")
            elif ch == "1":
                out.append("CT")
            elif ch == "2":
                out.append("CG")
            elif ch == "3":
                out.append("CC")
            elif ch == "4":
                out.append("TA")
            elif ch == "5":
                out.append("TT")
            elif ch == "6":
                out.append("TG")
            elif ch == "7":
                out.append("TC")
            elif ch == "8":
                out.append("GA")
            elif ch == "9":
                out.append("GT")
            elif ch == "a":
                out.append("GG")
            elif ch == "b":
                out.append("GC")

        elif prev == "TA":
            if ch == "0":
                out.append("GC")
            elif ch == "1":
                out.append("CA")
            elif ch == "2":
                out.append("CT")
            elif ch == "3":
                out.append("CG")
            elif ch == "4":
                out.append("CC")
            elif ch == "5":
                out.append("TA")
            elif ch == "6":
                out.append("TT")
            elif ch == "7":
                out.append("TG")
            elif ch == "8":
                out.append("TC")
            elif ch == "9":
                out.append("GA")
            elif ch == "a":
                out.append("GT")
            elif ch == "b":
                out.append("GG")

        elif prev == "GA":
            if ch == "0":
                out.append("GG")
            elif ch == "1":
                out.append("GC")
            elif ch == "2":
                out.append("CA")
            elif ch == "3":
                out.append("CT")
            elif ch == "4":
                out.append("CG")
            elif ch == "5":
                out.append("CC")
            elif ch == "6":
                out.append("TA")
            elif ch == "7":
                out.append("TT")
            elif ch == "8":
                out.append("TG")
            elif ch == "9":
                out.append("TC")
            elif ch == "a":
                out.append("GA")
            elif ch == "b":
                out.append("GT")

        elif prev == "CA":
            if ch == "0":
                out.append("GT")
            elif ch == "1":
                out.append("GG")
            elif ch == "2":
                out.append("GC")
            elif ch == "3":
                out.append("CA")
            elif ch == "4":
                out.append("CT")
            elif ch == "5":
                out.append("CG")
            elif ch == "6":
                out.append("CC")
            elif ch == "7":
                out.append("TA")
            elif ch == "8":
                out.append("TT")
            elif ch == "9":
                out.append("TG")
            elif ch == "a":
                out.append("TC")
            elif ch == "b":
                out.append("GA")

        elif prev == "AT":
            if ch == "0":
                out.append("GA")
            elif ch == "1":
                out.append("GT")
            elif ch == "2":
                out.append("GG")
            elif ch == "3":
                out.append("GC")
            elif ch == "4":
                out.append("CA")
            elif ch == "5":
                out.append("CT")
            elif ch == "6":
                out.append("CG")
            elif ch == "7":
                out.append("CC")
            elif ch == "8":
                out.append("AA")
            elif ch == "9":
                out.append("AT")
            elif ch == "a":
                out.append("AG")
            elif ch == "b":
                out.append("AC")

        elif prev == "TT":
            if ch == "0":
                out.append("AC")
            elif ch == "1":
                out.append("GA")
            elif ch == "2":
                out.append("GT")
            elif ch == "3":
                out.append("GG")
            elif ch == "4":
                out.append("GC")
            elif ch == "5":
                out.append("CA")
            elif ch == "6":
                out.append("CT")
            elif ch == "7":
                out.append("CG")
            elif ch == "8":
                out.append("CC")
            elif ch == "9":
                out.append("AA")
            elif ch == "a":
                out.append("AT")
            elif ch == "b":
                out.append("AG")

        elif prev == "GT":
            if ch == "0":
                out.append("AG")
            elif ch == "1":
                out.append("AC")
            elif ch == "2":
                out.append("GA")
            elif ch == "3":
                out.append("GT")
            elif ch == "4":
                out.append("GG")
            elif ch == "5":
                out.append("GC")
            elif ch == "6":
                out.append("CA")
            elif ch == "7":
                out.append("CT")
            elif ch == "8":
                out.append("CG")
            elif ch == "9":
                out.append("CC")
            elif ch == "a":
                out.append("AA")
            elif ch == "b":
                out.append("AT")

        elif prev == "CT":
            if ch == "0":
                out.append("AT")
            elif ch == "1":
                out.append("AG")
            elif ch == "2":
                out.append("AC")
            elif ch == "3":
                out.append("GA")
            elif ch == "4":
                out.append("GT")
            elif ch == "5":
                out.append("GG")
            elif ch == "6":
                out.append("GC")
            elif ch == "7":
                out.append("CA")
            elif ch == "8":
                out.append("CT")
            elif ch == "9":
                out.append("CG")
            elif ch == "a":
                out.append("CC")
            elif ch == "b":
                out.append("AA")

        elif prev == "AG":
            if ch == "0":
                out.append("TA")
            elif ch == "1":
                out.append("TT")
            elif ch == "2":
                out.append("TG")
            elif ch == "3":
                out.append("TC")
            elif ch == "4":
                out.append("AA")
            elif ch == "5":
                out.append("AT")
            elif ch == "6":
                out.append("AG")
            elif ch == "7":
                out.append("AC")
            elif ch == "8":
                out.append("CA")
            elif ch == "9":
                out.append("CT")
            elif ch == "a":
                out.append("CG")
            elif ch == "b":
                out.append("CC")

        elif prev == "TG":
            if ch == "0":
                out.append("CC")
            elif ch == "1":
                out.append("TA")
            elif ch == "2":
                out.append("TT")
            elif ch == "3":
                out.append("TG")
            elif ch == "4":
                out.append("TC")
            elif ch == "5":
                out.append("AA")
            elif ch == "6":
                out.append("AT")
            elif ch == "7":
                out.append("AG")
            elif ch == "8":
                out.append("AC")
            elif ch == "9":
                out.append("CA")
            elif ch == "a":
                out.append("CT")
            elif ch == "b":
                out.append("CG")

        elif prev == "GG":
            if ch == "0":
                out.append("CG")
            elif ch == "1":
                out.append("CC")
            elif ch == "2":
                out.append("TA")
            elif ch == "3":
                out.append("TT")
            elif ch == "4":
                out.append("TG")
            elif ch == "5":
                out.append("TC")
            elif ch == "6":
                out.append("AA")
            elif ch == "7":
                out.append("AT")
            elif ch == "8":
                out.append("AG")
            elif ch == "9":
                out.append("AC")
            elif ch == "a":
                out.append("CA")
            elif ch == "b":
                out.append("CT")

        elif prev == "CG":
            if ch == "0":
                out.append("CT")
            elif ch == "1":
                out.append("CG")
            elif ch == "2":
                out.append("CC")
            elif ch == "3":
                out.append("TA")
            elif ch == "4":
                out.append("TT")
            elif ch == "5":
                out.append("TG")
            elif ch == "6":
                out.append("TC")
            elif ch == "7":
                out.append("AA")
            elif ch == "8":
                out.append("AT")
            elif ch == "9":
                out.append("AG")
            elif ch == "a":
                out.append("AC")
            elif ch == "b":
                out.append("CA")

        elif prev == "AC":
            if ch == "0":
                out.append("AA")
            elif ch == "1":
                out.append("AT")
            elif ch == "2":
                out.append("AG")
            elif ch == "3":
                out.append("AC")
            elif ch == "4":
                out.append("TA")
            elif ch == "5":
                out.append("TT")
            elif ch == "6":
                out.append("TG")
            elif ch == "7":
                out.append("TC")
            elif ch == "8":
                out.append("GA")
            elif ch == "9":
                out.append("GT")
            elif ch == "a":
                out.append("GG")
            elif ch == "b":
                out.append("GC")

        elif prev == "TC":
            if ch == "0":
                out.append("GC")
            elif ch == "1":
                out.append("AA")
            elif ch == "2":
                out.append("AT")
            elif ch == "3":
                out.append("AG")
            elif ch == "4":
                out.append("AC")
            elif ch == "5":
                out.append("TA")
            elif ch == "6":
                out.append("TT")
            elif ch == "7":
                out.append("TG")
            elif ch == "8":
                out.append("TC")
            elif ch == "9":
                out.append("GA")
            elif ch == "a":
                out.append("GT")
            elif ch == "b":
                out.append("GG")

        elif prev == "GC":
            if ch == "0":
                out.append("GG")
            elif ch == "1":
                out.append("GC")
            elif ch == "2":
                out.append("AA")
            elif ch == "3":
                out.append("AT")
            elif ch == "4":
                out.append("AG")
            elif ch == "5":
                out.append("AC")
            elif ch == "6":
                out.append("TA")
            elif ch == "7":
                out.append("TT")
            elif ch == "8":
                out.append("TG")
            elif ch == "9":
                out.append("TC")
            elif ch == "a":
                out.append("GA")
            elif ch == "b":
                out.append("GT")

        elif prev == "CC":
            if ch == "0":
                out.append("GT")
            elif ch == "1":
                out.append("GG")
            elif ch == "2":
                out.append("GC")
            elif ch == "3":
                out.append("AA")
            elif ch == "4":
                out.append("AT")
            elif ch == "5":
                out.append("AG")
            elif ch == "6":
                out.append("AC")
            elif ch == "7":
                out.append("TA")
            elif ch == "8":
                out.append("TT")
            elif ch == "9":
                out.append("TG")
            elif ch == "a":
                out.append("TC")
            elif ch == "b":
                out.append("GA")
    return ''.join(out)


def Decoding_R1_B12(data):
    seq = [data[i:i+2] for i in range(0, len(data), 2)]
    new_seq = []
    for m in range(len(seq) - 1):
        n = m + 1
        if seq[m] == "AA":
            if seq[n] == "CA":
                new_seq.append("0")
            elif seq[n] == "CT":
                new_seq.append("1")
            elif seq[n] == "CG":
                new_seq.append("2")
            elif seq[n] == "CC":
                new_seq.append("3")
            elif seq[n] == "TA":
                new_seq.append("4")
            elif seq[n] == "TT":
                new_seq.append("5")
            elif seq[n] == "TG":
                new_seq.append("6")
            elif seq[n] == "TC":
                new_seq.append("7")
            elif seq[n] == "GA":
                new_seq.append("8")
            elif seq[n] == "GT":
                new_seq.append("9")
            elif seq[n] == "GG":
                new_seq.append("a")
            elif seq[n] == "GC":
                new_seq.append("b")

        elif seq[m] == "TA":
            if seq[n] == "GC":
                new_seq.append("0")
            elif seq[n] == "CA":
                new_seq.append("1")
            elif seq[n] == "CT":
                new_seq.append("2")
            elif seq[n] == "CG":
                new_seq.append("3")
            elif seq[n] == "CC":
                new_seq.append("4")
            elif seq[n] == "TA":
                new_seq.append("5")
            elif seq[n] == "TT":
                new_seq.append("6")
            elif seq[n] == "TG":
                new_seq.append("7")
            elif seq[n] == "TC":
                new_seq.append("8")
            elif seq[n] == "GA":
                new_seq.append("9")
            elif seq[n] == "GT":
                new_seq.append("a")
            elif seq[n] == "GG":
                new_seq.append("b")

        elif seq[m] == "GA":
            if seq[n] == "GG":
                new_seq.append("0")
            elif seq[n] == "GC":
                new_seq.append("1")
            elif seq[n] == "CA":
                new_seq.append("2")
            elif seq[n] == "CT":
                new_seq.append("3")
            elif seq[n] == "CG":
                new_seq.append("4")
            elif seq[n] == "CC":
                new_seq.append("5")
            elif seq[n] == "TA":
                new_seq.append("6")
            elif seq[n] == "TT":
                new_seq.append("7")
            elif seq[n] == "TG":
                new_seq.append("8")
            elif seq[n] == "TC":
                new_seq.append("9")
            elif seq[n] == "GA":
                new_seq.append("a")
            elif seq[n] == "GT":
                new_seq.append("b")

        elif seq[m] == "CA":
            if seq[n] == "GT":
                new_seq.append("0")
            elif seq[n] == "GG":
                new_seq.append("1")
            elif seq[n] == "GC":
                new_seq.append("2")
            elif seq[n] == "CA":
                new_seq.append("3")
            elif seq[n] == "CT":
                new_seq.append("4")
            elif seq[n] == "CG":
                new_seq.append("5")
            elif seq[n] == "CC":
                new_seq.append("6")
            elif seq[n] == "TA":
                new_seq.append("7")
            elif seq[n] == "TT":
                new_seq.append("8")
            elif seq[n] == "TG":
                new_seq.append("9")
            elif seq[n] == "TC":
                new_seq.append("a")
            elif seq[n] == "GA":
                new_seq.append("b")

        elif seq[m] == "AT":
            if seq[n] == "GA":
                new_seq.append("0")
            elif seq[n] == "GT":
                new_seq.append("1")
            elif seq[n] == "GG":
                new_seq.append("2")
            elif seq[n] == "GC":
                new_seq.append("3")
            elif seq[n] == "CA":
                new_seq.append("4")
            elif seq[n] == "CT":
                new_seq.append("5")
            elif seq[n] == "CG":
                new_seq.append("6")
            elif seq[n] == "CC":
                new_seq.append("7")
            elif seq[n] == "AA":
                new_seq.append("8")
            elif seq[n] == "AT":
                new_seq.append("9")
            elif seq[n] == "AG":
                new_seq.append("a")
            elif seq[n] == "AC":
                new_seq.append("b")

        elif seq[m] == "TT":
            if seq[n] == "AC":
                new_seq.append("0")
            elif seq[n] == "GA":
                new_seq.append("1")
            elif seq[n] == "GT":
                new_seq.append("2")
            elif seq[n] == "GG":
                new_seq.append("3")
            elif seq[n] == "GC":
                new_seq.append("4")
            elif seq[n] == "CA":
                new_seq.append("5")
            elif seq[n] == "CT":
                new_seq.append("6")
            elif seq[n] == "CG":
                new_seq.append("7")
            elif seq[n] == "CC":
                new_seq.append("8")
            elif seq[n] == "AA":
                new_seq.append("9")
            elif seq[n] == "AT":
                new_seq.append("a")
            elif seq[n] == "AG":
                new_seq.append("b")

        elif seq[m] == "GT":
            if seq[n] == "AG":
                new_seq.append("0")
            elif seq[n] == "AC":
                new_seq.append("1")
            elif seq[n] == "GA":
                new_seq.append("2")
            elif seq[n] == "GT":
                new_seq.append("3")
            elif seq[n] == "GG":
                new_seq.append("4")
            elif seq[n] == "GC":
                new_seq.append("5")
            elif seq[n] == "CA":
                new_seq.append("6")
            elif seq[n] == "CT":
                new_seq.append("7")
            elif seq[n] == "CG":
                new_seq.append("8")
            elif seq[n] == "CC":
                new_seq.append("9")
            elif seq[n] == "AA":
                new_seq.append("a")
            elif seq[n] == "AT":
                new_seq.append("b")

        elif seq[m] == "CT":
            if seq[n] == "AT":
                new_seq.append("0")
            elif seq[n] == "AG":
                new_seq.append("1")
            elif seq[n] == "AC":
                new_seq.append("2")
            elif seq[n] == "GA":
                new_seq.append("3")
            elif seq[n] == "GT":
                new_seq.append("4")
            elif seq[n] == "GG":
                new_seq.append("5")
            elif seq[n] == "GC":
                new_seq.append("6")
            elif seq[n] == "CA":
                new_seq.append("7")
            elif seq[n] == "CT":
                new_seq.append("8")
            elif seq[n] == "CG":
                new_seq.append("9")
            elif seq[n] == "CC":
                new_seq.append("a")
            elif seq[n] == "AA":
                new_seq.append("b")

        elif seq[m] == "AG":
            if seq[n] == "TA":
                new_seq.append("0")
            elif seq[n] == "TT":
                new_seq.append("1")
            elif seq[n] == "TG":
                new_seq.append("2")
            elif seq[n] == "TC":
                new_seq.append("3")
            elif seq[n] == "AA":
                new_seq.append("4")
            elif seq[n] == "AT":
                new_seq.append("5")
            elif seq[n] == "AG":
                new_seq.append("6")
            elif seq[n] == "AC":
                new_seq.append("7")
            elif seq[n] == "CA":
                new_seq.append("8")
            elif seq[n] == "CT":
                new_seq.append("9")
            elif seq[n] == "CG":
                new_seq.append("a")
            elif seq[n] == "CC":
                new_seq.append("b")

        elif seq[m] == "TG":
            if seq[n] == "CC":
                new_seq.append("0")
            elif seq[n] == "TA":
                new_seq.append("1")
            elif seq[n] == "TT":
                new_seq.append("2")
            elif seq[n] == "TG":
                new_seq.append("3")
            elif seq[n] == "TC":
                new_seq.append("4")
            elif seq[n] == "AA":
                new_seq.append("5")
            elif seq[n] == "AT":
                new_seq.append("6")
            elif seq[n] == "AG":
                new_seq.append("7")
            elif seq[n] == "AC":
                new_seq.append("8")
            elif seq[n] == "CA":
                new_seq.append("9")
            elif seq[n] == "CT":
                new_seq.append("a")
            elif seq[n] == "CG":
                new_seq.append("b")

        elif seq[m] == "GG":
            if seq[n] == "CG":
                new_seq.append("0")
            elif seq[n] == "CC":
                new_seq.append("1")
            elif seq[n] == "TA":
                new_seq.append("2")
            elif seq[n] == "TT":
                new_seq.append("3")
            elif seq[n] == "TG":
                new_seq.append("4")
            elif seq[n] == "TC":
                new_seq.append("5")
            elif seq[n] == "AA":
                new_seq.append("6")
            elif seq[n] == "AT":
                new_seq.append("7")
            elif seq[n] == "AG":
                new_seq.append("8")
            elif seq[n] == "AC":
                new_seq.append("9")
            elif seq[n] == "CA":
                new_seq.append("a")
            elif seq[n] == "CT":
                new_seq.append("b")

        elif seq[m] == "CG":
            if seq[n] == "CT":
                new_seq.append("0")
            elif seq[n] == "CG":
                new_seq.append("1")
            elif seq[n] == "CC":
                new_seq.append("2")
            elif seq[n] == "TA":
                new_seq.append("3")
            elif seq[n] == "TT":
                new_seq.append("4")
            elif seq[n] == "TG":
                new_seq.append("5")
            elif seq[n] == "TC":
                new_seq.append("6")
            elif seq[n] == "AA":
                new_seq.append("7")
            elif seq[n] == "AT":
                new_seq.append("8")
            elif seq[n] == "AG":
                new_seq.append("9")
            elif seq[n] == "AC":
                new_seq.append("a")
            elif seq[n] == "CA":
                new_seq.append("b")

        elif seq[m] == "AC":
            if seq[n] == "AA":
                new_seq.append("0")
            elif seq[n] == "AT":
                new_seq.append("1")
            elif seq[n] == "AG":
                new_seq.append("2")
            elif seq[n] == "AC":
                new_seq.append("3")
            elif seq[n] == "TA":
                new_seq.append("4")
            elif seq[n] == "TT":
                new_seq.append("5")
            elif seq[n] == "TG":
                new_seq.append("6")
            elif seq[n] == "TC":
                new_seq.append("7")
            elif seq[n] == "GA":
                new_seq.append("8")
            elif seq[n] == "GT":
                new_seq.append("9")
            elif seq[n] == "GG":
                new_seq.append("a")
            elif seq[n] == "GC":
                new_seq.append("b")

        elif seq[m] == "TC":
            if seq[n] == "GC":
                new_seq.append("0")
            elif seq[n] == "AA":
                new_seq.append("1")
            elif seq[n] == "AT":
                new_seq.append("2")
            elif seq[n] == "AG":
                new_seq.append("3")
            elif seq[n] == "AC":
                new_seq.append("4")
            elif seq[n] == "TA":
                new_seq.append("5")
            elif seq[n] == "TT":
                new_seq.append("6")
            elif seq[n] == "TG":
                new_seq.append("7")
            elif seq[n] == "TC":
                new_seq.append("8")
            elif seq[n] == "GA":
                new_seq.append("9")
            elif seq[n] == "GT":
                new_seq.append("a")
            elif seq[n] == "GG":
                new_seq.append("b")

        elif seq[m] == "GC":
            if seq[n] == "GG":
                new_seq.append("0")
            elif seq[n] == "GC":
                new_seq.append("1")
            elif seq[n] == "AA":
                new_seq.append("2")
            elif seq[n] == "AT":
                new_seq.append("3")
            elif seq[n] == "AG":
                new_seq.append("4")
            elif seq[n] == "AC":
                new_seq.append("5")
            elif seq[n] == "TA":
                new_seq.append("6")
            elif seq[n] == "TT":
                new_seq.append("7")
            elif seq[n] == "TG":
                new_seq.append("8")
            elif seq[n] == "TC":
                new_seq.append("9")
            elif seq[n] == "GA":
                new_seq.append("a")
            elif seq[n] == "GT":
                new_seq.append("b")

        elif seq[m] == "CC":
            if seq[n] == "GT":
                new_seq.append("0")
            elif seq[n] == "GG":
                new_seq.append("1")
            elif seq[n] == "GC":
                new_seq.append("2")
            elif seq[n] == "AA":
                new_seq.append("3")
            elif seq[n] == "AT":
                new_seq.append("4")
            elif seq[n] == "AG":
                new_seq.append("5")
            elif seq[n] == "AC":
                new_seq.append("6")
            elif seq[n] == "TA":
                new_seq.append("7")
            elif seq[n] == "TT":
                new_seq.append("8")
            elif seq[n] == "TG":
                new_seq.append("9")
            elif seq[n] == "TC":
                new_seq.append("a")
            elif seq[n] == "GA":
                new_seq.append("b")
    return ''.join(new_seq)


def Encoding_R0_B9(seq):
    s = ''.join(seq)
    out = ["AT"]  
    for ch in s:
        prev = out[-1]
        if prev == "TA":
            if ch == "0":
                out.append("CA")
            elif ch == "1":
                out.append("CT")
            elif ch == "2":
                out.append("CG")
            elif ch == "3":
                out.append("GA")
            elif ch == "4":
                out.append("GT")
            elif ch == "5":
                out.append("GC")
            elif ch == "6":
                out.append("TA")
            elif ch == "7":
                out.append("TG")
            elif ch == "8":
                out.append("TC")

        elif prev == "GA":
            if ch == "0":
                out.append("TC")
            elif ch == "1":
                out.append("CA")
            elif ch == "2":
                out.append("CT")
            elif ch == "3":
                out.append("CG")
            elif ch == "4":
                out.append("GA")
            elif ch == "5":
                out.append("GT")
            elif ch == "6":
                out.append("GC")
            elif ch == "7":
                out.append("TA")
            elif ch == "8":
                out.append("TG")

        elif prev == "CA":
            if ch == "0":
                out.append("TG")
            elif ch == "1":
                out.append("TC")
            elif ch == "2":
                out.append("CA")
            elif ch == "3":
                out.append("CT")
            elif ch == "4":
                out.append("CG")
            elif ch == "5":
                out.append("GA")
            elif ch == "6":
                out.append("GT")
            elif ch == "7":
                out.append("GC")
            elif ch == "8":
                out.append("TA")

        elif prev == "AT":
            if ch == "0":
                out.append("AT")
            elif ch == "1":
                out.append("AG")
            elif ch == "2":
                out.append("AC")
            elif ch == "3":
                out.append("CA")
            elif ch == "4":
                out.append("CT")
            elif ch == "5":
                out.append("CG")
            elif ch == "6":
                out.append("GA")
            elif ch == "7":
                out.append("GT")
            elif ch == "8":
                out.append("GC")

        elif prev == "GT":
            if ch == "0":
                out.append("GC")
            elif ch == "1":
                out.append("AT")
            elif ch == "2":
                out.append("AG")
            elif ch == "3":
                out.append("AC")
            elif ch == "4":
                out.append("CA")
            elif ch == "5":
                out.append("CT")
            elif ch == "6":
                out.append("CG")
            elif ch == "7":
                out.append("GA")
            elif ch == "8":
                out.append("GT")

        elif prev == "CT":
            if ch == "0":
                out.append("GT")
            elif ch == "1":
                out.append("GC")
            elif ch == "2":
                out.append("AT")
            elif ch == "3":
                out.append("AG")
            elif ch == "4":
                out.append("AC")
            elif ch == "5":
                out.append("CA")
            elif ch == "6":
                out.append("CT")
            elif ch == "7":
                out.append("CG")
            elif ch == "8":
                out.append("GA")

        elif prev == "AG":
            if ch == "0":
                out.append("TA")
            elif ch == "1":
                out.append("TG")
            elif ch == "2":
                out.append("TC")
            elif ch == "3":
                out.append("AT")
            elif ch == "4":
                out.append("AG")
            elif ch == "5":
                out.append("AC")
            elif ch == "6":
                out.append("CA")
            elif ch == "7":
                out.append("CT")
            elif ch == "8":
                out.append("CG")

        elif prev == "TG":
            if ch == "0":
                out.append("CG")
            elif ch == "1":
                out.append("TA")
            elif ch == "2":
                out.append("TG")
            elif ch == "3":
                out.append("TC")
            elif ch == "4":
                out.append("AT")
            elif ch == "5":
                out.append("AG")
            elif ch == "6":
                out.append("AC")
            elif ch == "7":
                out.append("CA")
            elif ch == "8":
                out.append("CT")

        elif prev == "CG":
            if ch == "0":
                out.append("CT")
            elif ch == "1":
                out.append("CG")
            elif ch == "2":
                out.append("TA")
            elif ch == "3":
                out.append("TG")
            elif ch == "4":
                out.append("TC")
            elif ch == "5":
                out.append("AT")
            elif ch == "6":
                out.append("AG")
            elif ch == "7":
                out.append("AC")
            elif ch == "8":
                out.append("CA")

        elif prev == "AC":
            if ch == "0":
                out.append("GA")
            elif ch == "1":
                out.append("GT")
            elif ch == "2":
                out.append("GC")
            elif ch == "3":
                out.append("TA")
            elif ch == "4":
                out.append("TG")
            elif ch == "5":
                out.append("TC")
            elif ch == "6":
                out.append("AT")
            elif ch == "7":
                out.append("AG")
            elif ch == "8":
                out.append("AC")

        elif prev == "TC":
            if ch == "0":
                out.append("AC")
            elif ch == "1":
                out.append("GA")
            elif ch == "2":
                out.append("GT")
            elif ch == "3":
                out.append("GC")
            elif ch == "4":
                out.append("TA")
            elif ch == "5":
                out.append("TG")
            elif ch == "6":
                out.append("TC")
            elif ch == "7":
                out.append("AT")
            elif ch == "8":
                out.append("AG")

        elif prev == "GC":
            if ch == "0":
                out.append("AG")
            elif ch == "1":
                out.append("AC")
            elif ch == "2":
                out.append("GA")
            elif ch == "3":
                out.append("GT")
            elif ch == "4":
                out.append("GC")
            elif ch == "5":
                out.append("TA")
            elif ch == "6":
                out.append("TG")
            elif ch == "7":
                out.append("TC")
            elif ch == "8":
                out.append("AT")
    return ''.join(out)


def Decoding_R0_B9(data):
    seq = [data[i:i+2] for i in range(0, len(data), 2)]
    new_seq = []
    for m in range(len(seq) - 1):
        n = m + 1
        if seq[m] == "TA":
            if seq[n] == "CA":
                new_seq.append("0")
            elif seq[n] == "CT":
                new_seq.append("1")
            elif seq[n] == "CG":
                new_seq.append("2")
            elif seq[n] == "GA":
                new_seq.append("3")
            elif seq[n] == "GT":
                new_seq.append("4")
            elif seq[n] == "GC":
                new_seq.append("5")
            elif seq[n] == "TA":
                new_seq.append("6")
            elif seq[n] == "TG":
                new_seq.append("7")
            elif seq[n] == "TC":
                new_seq.append("8")

        elif seq[m] == "GA":
            if seq[n] == "TC":
                new_seq.append("0")
            elif seq[n] == "CA":
                new_seq.append("1")
            elif seq[n] == "CT":
                new_seq.append("2")
            elif seq[n] == "CG":
                new_seq.append("3")
            elif seq[n] == "GA":
                new_seq.append("4")
            elif seq[n] == "GT":
                new_seq.append("5")
            elif seq[n] == "GC":
                new_seq.append("6")
            elif seq[n] == "TA":
                new_seq.append("7")
            elif seq[n] == "TG":
                new_seq.append("8")

        elif seq[m] == "CA":
            if seq[n] == "TG":
                new_seq.append("0")
            elif seq[n] == "TC":
                new_seq.append("1")
            elif seq[n] == "CA":
                new_seq.append("2")
            elif seq[n] == "CT":
                new_seq.append("3")
            elif seq[n] == "CG":
                new_seq.append("4")
            elif seq[n] == "GA":
                new_seq.append("5")
            elif seq[n] == "GT":
                new_seq.append("6")
            elif seq[n] == "GC":
                new_seq.append("7")
            elif seq[n] == "TA":
                new_seq.append("8")

        elif seq[m] == "AT":
            if seq[n] == "AT":
                new_seq.append("0")
            elif seq[n] == "AG":
                new_seq.append("1")
            elif seq[n] == "AC":
                new_seq.append("2")
            elif seq[n] == "CA":
                new_seq.append("3")
            elif seq[n] == "CT":
                new_seq.append("4")
            elif seq[n] == "CG":
                new_seq.append("5")
            elif seq[n] == "GA":
                new_seq.append("6")
            elif seq[n] == "GT":
                new_seq.append("7")
            elif seq[n] == "GC":
                new_seq.append("8")

        elif seq[m] == "GT":
            if seq[n] == "GC":
                new_seq.append("0")
            elif seq[n] == "AT":
                new_seq.append("1")
            elif seq[n] == "AG":
                new_seq.append("2")
            elif seq[n] == "AC":
                new_seq.append("3")
            elif seq[n] == "CA":
                new_seq.append("4")
            elif seq[n] == "CT":
                new_seq.append("5")
            elif seq[n] == "CG":
                new_seq.append("6")
            elif seq[n] == "GA":
                new_seq.append("7")
            elif seq[n] == "GT":
                new_seq.append("8")

        elif seq[m] == "CT":
            if seq[n] == "GT":
                new_seq.append("0")
            elif seq[n] == "GC":
                new_seq.append("1")
            elif seq[n] == "AT":
                new_seq.append("2")
            elif seq[n] == "AG":
                new_seq.append("3")
            elif seq[n] == "AC":
                new_seq.append("4")
            elif seq[n] == "CA":
                new_seq.append("5")
            elif seq[n] == "CT":
                new_seq.append("6")
            elif seq[n] == "CG":
                new_seq.append("7")
            elif seq[n] == "GA":
                new_seq.append("8")

        elif seq[m] == "AG":
            if seq[n] == "TA":
                new_seq.append("0")
            elif seq[n] == "TG":
                new_seq.append("1")
            elif seq[n] == "TC":
                new_seq.append("2")
            elif seq[n] == "AT":
                new_seq.append("3")
            elif seq[n] == "AG":
                new_seq.append("4")
            elif seq[n] == "AC":
                new_seq.append("5")
            elif seq[n] == "CA":
                new_seq.append("6")
            elif seq[n] == "CT":
                new_seq.append("7")
            elif seq[n] == "CG":
                new_seq.append("8")

        elif seq[m] == "TG":
            if seq[n] == "CG":
                new_seq.append("0")
            elif seq[n] == "TA":
                new_seq.append("1")
            elif seq[n] == "TG":
                new_seq.append("2")
            elif seq[n] == "TC":
                new_seq.append("3")
            elif seq[n] == "AT":
                new_seq.append("4")
            elif seq[n] == "AG":
                new_seq.append("5")
            elif seq[n] == "AC":
                new_seq.append("6")
            elif seq[n] == "CA":
                new_seq.append("7")
            elif seq[n] == "CT":
                new_seq.append("8")

        elif seq[m] == "CG":
            if seq[n] == "CT":
                new_seq.append("0")
            elif seq[n] == "CG":
                new_seq.append("1")
            elif seq[n] == "TA":
                new_seq.append("2")
            elif seq[n] == "TG":
                new_seq.append("3")
            elif seq[n] == "TC":
                new_seq.append("4")
            elif seq[n] == "AT":
                new_seq.append("5")
            elif seq[n] == "AG":
                new_seq.append("6")
            elif seq[n] == "AC":
                new_seq.append("7")
            elif seq[n] == "CA":
                new_seq.append("8")

        elif seq[m] == "AC":
            if seq[n] == "GA":
                new_seq.append("0")
            elif seq[n] == "GT":
                new_seq.append("1")
            elif seq[n] == "GC":
                new_seq.append("2")
            elif seq[n] == "TA":
                new_seq.append("3")
            elif seq[n] == "TG":
                new_seq.append("4")
            elif seq[n] == "TC":
                new_seq.append("5")
            elif seq[n] == "AT":
                new_seq.append("6")
            elif seq[n] == "AG":
                new_seq.append("7")
            elif seq[n] == "AC":
                new_seq.append("8")

        elif seq[m] == "TC":
            if seq[n] == "AC":
                new_seq.append("0")
            elif seq[n] == "GA":
                new_seq.append("1")
            elif seq[n] == "GT":
                new_seq.append("2")
            elif seq[n] == "GC":
                new_seq.append("3")
            elif seq[n] == "TA":
                new_seq.append("4")
            elif seq[n] == "TG":
                new_seq.append("5")
            elif seq[n] == "TC":
                new_seq.append("6")
            elif seq[n] == "AT":
                new_seq.append("7")
            elif seq[n] == "AG":
                new_seq.append("8")

        elif seq[m] == "GC":
            if seq[n] == "AG":
                new_seq.append("0")
            elif seq[n] == "AC":
                new_seq.append("1")
            elif seq[n] == "GA":
                new_seq.append("2")
            elif seq[n] == "GT":
                new_seq.append("3")
            elif seq[n] == "GC":
                new_seq.append("4")
            elif seq[n] == "TA":
                new_seq.append("5")
            elif seq[n] == "TG":
                new_seq.append("6")
            elif seq[n] == "TC":
                new_seq.append("7")
            elif seq[n] == "AT":
                new_seq.append("8")
    return ''.join(new_seq)
