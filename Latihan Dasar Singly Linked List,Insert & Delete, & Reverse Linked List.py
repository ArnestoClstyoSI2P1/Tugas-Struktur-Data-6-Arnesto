# Soal 1 – Dasar Singly Linked List (Easy)

# Buatlah sebuah class Node dan SinglyLinkedList di Python.

# Ketentuan:

#Setiap node memiliki atribut:
# data
# next
# Implementasikan method:
# append(data) → menambahkan data di akhir list
# display() → menampilkan seluruh isi linked list

# Contoh Output:

# Input: 10 → 20 → 30
# Output: 10 -> 20 -> 30 -> None
# Soal 2 – Operasi Insert dan Delete (Medium)

# Kembangkan program pada Soal 1 dengan menambahkan fitur berikut:

# Ketentuan:

# Method:
# insert_at_beginning(data)
# delete(data) → menghapus node pertama yang memiliki nilai tersebut
# Jika data tidak ditemukan, tampilkan pesan: "Data tidak ditemukan"

# Contoh:

#List awal: 10 -> 20 -> 30 -> None
# Insert awal: 5
# Hapus: 20

# Output akhir:
# 5 -> 10 -> 30 -> None
# Soal 3 – Reverse Singly Linked List (Hard)

# Buatlah fungsi untuk membalik (reverse) sebuah singly linked list.

# Ketentuan:

# Gunakan pendekatan iteratif (tanpa recursion).
# Implementasikan method:
# reverse()
# Tampilkan list sebelum dan sesudah dibalik.

# Contoh:

# Input:
# 1 -> 2 -> 3 -> 4 -> None

# Output:
# Sebelum reverse:
# 1 -> 2 -> 3 -> 4 -> None

# Sesudah reverse:
# 4 -> 3 -> 2 -> 1 -> None

# class Node:
#   def __init__(self, data):
#        self.data = data
#        self.next = None


# class SinglyLinkedList:
#   def __init__(self):
#       self.head = None

#   def append(self, data):
#       new_node = Node(data)

#       if self.head is None:
#           self.head = new_node
#           return

#       current = self.head
#       while current.next:
#           current = current.next

#       current.next = new_node

#   def display(self):
#       current = self.head
#       while current:
#           print(current.data, end=" -> ")
#           current = current.next
#       print("None")


# Contoh penggunaan
# sll = SinglyLinkedList()
# sll.append(10)
# sll.append(20)
# sll.append(30)

# sll.display()

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # ── Soal 1 ──────────────────────────────────────────────
    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    # ── Soal 2 ──────────────────────────────────────────────
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def delete(self, data):
        # Kasus: list kosong
        if self.head is None:
            print("Data tidak ditemukan")
            return

        # Kasus: node yang dihapus adalah head
        if self.head.data == data:
            self.head = self.head.next
            return

        # Kasus: node ada di tengah / akhir
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next

        print("Data tidak ditemukan")

    # ── Soal 3 ──────────────────────────────────────────────
    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next   # simpan node berikutnya
            current.next = prev        # balik pointer
            prev = current             # geser prev maju
            current = next_node        # geser current maju
        self.head = prev


# ════════════════════════════════════════════════════════════
# Demo Soal 1
# ════════════════════════════════════════════════════════════
print("=" * 40)
print("SOAL 1 – Dasar Singly Linked List")
print("=" * 40)
sll = SinglyLinkedList()
sll.append(10)
sll.append(20)
sll.append(30)
sll.display()
# Output: 10 -> 20 -> 30 -> None

# ════════════════════════════════════════════════════════════
# Demo Soal 2
# ════════════════════════════════════════════════════════════
print()
print("=" * 40)
print("SOAL 2 – Insert & Delete")
print("=" * 40)
sll2 = SinglyLinkedList()
sll2.append(10)
sll2.append(20)
sll2.append(30)
print("List awal        :", end=" ")
sll2.display()

sll2.insert_at_beginning(5)
print("Setelah insert 5 :", end=" ")
sll2.display()

sll2.delete(20)
print("Setelah hapus 20 :", end=" ")
sll2.display()

sll2.delete(99)   # data tidak ada → pesan error
# Output: 5 -> 10 -> 30 -> None

# ════════════════════════════════════════════════════════════
# Demo Soal 3
# ════════════════════════════════════════════════════════════
print()
print("=" * 40)
print("SOAL 3 – Reverse Linked List")
print("=" * 40)
sll3 = SinglyLinkedList()
for val in [1, 2, 3, 4]:
    sll3.append(val)

print("Sebelum reverse:")
sll3.display()

sll3.reverse()

print("Sesudah reverse:")
sll3.display()
# Output: 4 -> 3 -> 2 -> 1 -> None




