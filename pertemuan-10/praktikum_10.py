
class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # Menambahkan data ke dalam BST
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

    # Mencari data dalam BST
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

    # Mencari simpul dengan nilai terkecil
    def find_min_node(self, node):
        current = node

        while current is not None and current.left is not None:
            current = current.left

        return current

    # Menghapus simpul berdasarkan kunci
    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if node is None:
            return None

        # Mencari posisi simpul
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)

        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)

        else:
            # Kasus 1 dan 2: tidak memiliki anak atau satu anak
            if node.left is None:
                return node.right

            elif node.right is None:
                return node.left

            # Kasus 3: memiliki dua anak
            successor = self.find_min_node(node.right)
            node.key = successor.key

            node.right = self._delete_recursive(
                node.right, successor.key
            )

        return node


# PROGRAM UTAMA
if __name__ == "__main__":

    # PENGUJIAN TUGAS 1
    bst = BinarySearchTree()

    data = [50, 30, 70, 20, 40, 60, 80]

    for angka in data:
        bst.insert(angka)

    print("=== BINARY SEARCH TREE ===")
    print("Data yang dimasukkan:", data)

    print("\nHasil In-Order Traversal:")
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

    # Kasus 1: Menghapus leaf node
    bst_delete.delete(20)
    print("Setelah menghapus 20:", bst_delete.inorder_traversal())

    # Kasus 2: Menghapus simpul dengan satu anak
    bst_delete.delete(30)
    print("Setelah menghapus 30:", bst_delete.inorder_traversal())

    # Kasus 3: Menghapus simpul dengan dua anak
    bst_delete.delete(50)
    print("Setelah menghapus 50:", bst_delete.inorder_traversal())

    print("Root baru:", bst_delete.root.key)
