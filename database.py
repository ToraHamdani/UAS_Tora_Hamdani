# database.py
import os

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = new_node

class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        if len(self.items) > 0:
            return self.items.pop()
        return None

def load_data():
    ll = LinkedList()
    # Jika file csv belum ada, buat baru dengan baris header
    if not os.path.exists("jadwal.csv"):
        with open("jadwal.csv", "w") as f:
            f.write("id,hari,mata_kuliah,dosen,jam_mulai,ruangan\n")
        return ll
        
    with open("jadwal.csv", "r") as f:
        lines = f.readlines()
        if len(lines) <= 1: 
            return ll
            
        for line in lines[1:]: # Lewati baris header pertama
            if line.strip() and "," in line:
                part = line.strip().split(",")
                if len(part) == 6: # Validasi agar tidak indeks out of range
                    ll.append({
                        "id": part[0], 
                        "hari": part[1], 
                        "matkul": part[2], 
                        "dosen": part[3], 
                        "jam": part[4], 
                        "ruang": part[5]
                    })
    return ll

def save_data(ll):
    with open("jadwal.csv", "w") as f:
        f.write("id,hari,mata_kuliah,dosen,jam_mulai,ruangan\n")
        curr = ll.head
        while curr is not None:
            j = curr.data
            f.write(f"{j['id']},{j['hari']},{j['matkul']},{j['dosen']},{j['jam']},{j['ruang']}\n")
            curr = curr.next