
class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # Menambahkan data
    def insert(self, key):
        self.root = self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key)

        return node

    # Mencari data
    def search(self, key):
        return self._search_recursive(self.root, key)

    def _search_recursive(self, node, key):
        if node is None:
            return False

        if key == node.key:
            return True
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)

    # In-Order Traversal
    def inorder_traversal(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)

    # TUGAS 2: DELETE
    def find_min_node(self, node):
        current = node

        while current is not None and current.left is not None:
            current = current.left

        return current

    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)

        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)

        else:
            if node.left is None:
                return node.right

            elif node.right is None:
                return node.left

            successor = self.find_min_node(node.right)
            node.key = successor.key
            node.right = self._delete_recursive(
                node.right, successor.key
            )

        return node

    # TUGAS 3: MENGHITUNG TINGGI POHON
    def get_height(self, node):
        """Menghitung tinggi pohon. Pohon kosong = -1."""
        if node is None:
            return -1

        return 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

    # TUGAS 3: MENGHITUNG BALANCE FACTOR
    def get_balance_factor(self, node):
        """Balance Factor = Height(Left) - Height(Right)."""
        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )


# FUNGSI ROTASI AVL TREE

def right_rotate(z):
    """Rotasi kanan untuk kasus Left-Left (LL)."""
    y = z.left
    t3 = y.right

    y.right = z
    z.left = t3

    return y


def left_rotate(z):
    """Rotasi kiri untuk kasus Right-Right (RR)."""
    y = z.right
    t2 = y.left

    y.left = z
    z.right = t2

    return y


# PROGRAM UTAMA
if __name__ == "__main__":

    # PENGUJIAN TUGAS 1
    bst = BinarySearchTree()
    data = [50, 30, 70, 20, 40, 60, 80]

    for angka in data:
        bst.insert(angka)

    print("=== BINARY SEARCH TREE ===")
    print("Data yang dimasukkan:", data)
    print("Hasil In-Order Traversal:")
    print(bst.inorder_traversal())

    print("\n=== PENGUJIAN SEARCH ===")
    print("Mencari angka 40:", bst.search(40))
    print("Mencari angka 99:", bst.search(99))

    # PENGUJIAN TUGAS 2
    bst_delete = BinarySearchTree()
    data_delete = [50, 30, 70, 20, 40, 60, 80]

    for angka in data_delete:
        bst_delete.insert(angka)

    print("\n=== PENGUJIAN DELETE ===")

    bst_delete.delete(20)
    print("Setelah menghapus 20:", bst_delete.inorder_traversal())

    bst_delete.delete(30)
    print("Setelah menghapus 30:", bst_delete.inorder_traversal())

    bst_delete.delete(50)
    print("Setelah menghapus 50:", bst_delete.inorder_traversal())
    print("Root baru:", bst_delete.root.key)

    # PENGUJIAN TUGAS 3
    print("\n=== PENGUJIAN TUGAS 3: AVL TREE ===")

    # 1. Pohon seimbang
    bst_balanced = BinarySearchTree()
    data_balanced = [40, 20, 60, 10, 30, 50, 70]

    for angka in data_balanced:
        bst_balanced.insert(angka)

    print("\n=== POHON SEIMBANG ===")
    print("Tinggi pohon:",
          bst_balanced.get_height(bst_balanced.root))
    print("Balance Factor:",
          bst_balanced.get_balance_factor(bst_balanced.root))

    # 2. Pohon miring (Skewed BST)
    bst_skewed = BinarySearchTree()
    data_skewed = [10, 20, 30, 40, 50, 60, 70]

    for angka in data_skewed:
        bst_skewed.insert(angka)

    print("\n=== POHON MIRING (SKEWED BST) ===")
    print("Tinggi sebelum rotasi:",
          bst_skewed.get_height(bst_skewed.root))
    print("Balance Factor:",
          bst_skewed.get_balance_factor(bst_skewed.root))

    # 3. Menerapkan Rotasi Kiri
    print("\n=== SIMULASI ROTASI KIRI (RR) ===")

    tinggi_sebelum = bst_skewed.get_height(bst_skewed.root)

    bst_skewed.root = left_rotate(bst_skewed.root)

    tinggi_sesudah = bst_skewed.get_height(bst_skewed.root)

    print("Root baru:", bst_skewed.root.key)
    print("Tinggi sebelum rotasi:", tinggi_sebelum)
    print("Tinggi sesudah rotasi:", tinggi_sesudah)

    # 4. Simulasi Rotasi Kanan
    print("\n=== SIMULASI ROTASI KANAN (LL) ===")

    root_ll = BSTNode(30)
    root_ll.left = BSTNode(20)
    root_ll.left.left = BSTNode(10)

    print("Root sebelum rotasi:", root_ll.key)

    root_ll = right_rotate(root_ll)

    print("Root sesudah rotasi:", root_ll.key)
    print("Anak kiri:", root_ll.left.key)
    print("Anak kanan:", root_ll.right.key)

