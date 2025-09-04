from graphviz import Digraph
import random

class Node:
    def __init__(self, valor):
        self.valor = valor
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, valor):
        def _insert(node, valor):
            if not node:
                return Node(valor)
            if valor < node.valor:
                node.left = _insert(node.left, valor)
            elif valor > node.valor:
                node.right = _insert(node.right, valor)
            return node
        self.root = _insert(self.root, valor)

    def search(self, valor):
        def _search(node, valor):
            if not node:
                return None
            if valor == node.valor:
                return node
            elif valor < node.valor:
                return _search(node.left, valor)
            else:
                return _search(node.right, valor)
        return _search(self.root, valor)

    def delete(self, valor):
        def _min_value_node(node):
            current = node
            while current.left:
                current = current.left
            return current

        def _delete(node, valor):
            if not node:
                return node
            if valor < node.valor:
                node.left = _delete(node.left, valor)
            elif valor > node.valor:
                node.right = _delete(node.right, valor)
            else:
                # Caso 1: sem filhos
                if not node.left and not node.right:
                    return None
                # Caso 2: um filho
                if not node.left:
                    return node.right
                if not node.right:
                    return node.left
                # Caso 3: dois filhos
                temp = _min_value_node(node.right)
                node.valor = temp.valor
                node.right = _delete(node.right, temp.valor)
            return node
        self.root = _delete(self.root, valor)

    def height(self):
        def _height(node):
            if not node:
                return -1
            return 1 + max(_height(node.left), _height(node.right))
        return _height(self.root)

    def depth(self, valor):
        def _depth(node, valor, d):
            if not node:
                return -1
            if valor == node.valor:
                return d
            elif valor < node.valor:
                return _depth(node.left, valor, d+1)
            else:
                return _depth(node.right, valor, d+1)
        return _depth(self.root, valor, 0)

    def visualize(self, filename='bst'):
        dot = Digraph()
        def _add_edges(node):
            if not node:
                return
            dot.node(str(node.valor))
            if node.left:
                dot.node(str(node.left.valor))
                dot.edge(str(node.valor), str(node.left.valor))
                _add_edges(node.left)
            if node.right:
                dot.node(str(node.right.valor))
                dot.edge(str(node.valor), str(node.right.valor))
                _add_edges(node.right)
        _add_edges(self.root)
        dot.render(filename, view=True, format='png')

# Demonstração com valores fixos
print("Árvore com valores fixos:")
valores_fixos = [55, 30, 80, 20, 45, 70, 90]
bst1 = BinarySearchTree()
for v in valores_fixos:
    bst1.insert(v)
bst1.visualize('bst_fixos')

print("Busca pelo valor 45:", bst1.search(45) is not None)
print("Removendo o valor 30...")
bst1.delete(30)
bst1.visualize('bst_fixos_removido')
print("Inserindo o valor 35...")
bst1.insert(35)
bst1.visualize('bst_fixos_inserido')

print("Altura da árvore:", bst1.height())
print("Profundidade do nó 45:", bst1.depth(45))

# Demonstração com valores randômicos
print("\nÁrvore com valores randômicos:")
valores_rand = random.sample(range(1, 201), 15)
print("Valores:", valores_rand)
bst2 = BinarySearchTree()
for v in valores_rand:
    bst2.insert(v)
bst2.visualize('bst_random')
print("Altura da árvore randômica:", bst2.height())