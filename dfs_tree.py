from collections import deque


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def build_tree(letters):
    """Build the tree level by level (left to right), one letter per node."""
    if not letters:
        return None

    root = Node(letters[0])
    queue = deque([root])
    i = 1
    while i < len(letters):
        current = queue.popleft()

        current.left = Node(letters[i])
        queue.append(current.left)
        i += 1

        if i < len(letters):
            current.right = Node(letters[i])
            queue.append(current.right)
            i += 1
    return root


def pre_order(node, out):      # Root -> Left -> Right
    if node is None:
        return
    out.append(node.data)
    pre_order(node.left, out)
    pre_order(node.right, out)


def in_order(node, out):       # Left -> Root -> Right
    if node is None:
        return
    in_order(node.left, out)
    out.append(node.data)
    in_order(node.right, out)


def post_order(node, out):     # Left -> Right -> Root
    if node is None:
        return
    post_order(node.left, out)
    post_order(node.right, out)
    out.append(node.data)


def main():
    first = input("Enter first name: ")
    last = input("Enter last name: ")

    letters = "".join((first + last).split()).upper()
    root = build_tree(letters)

    print("Letters:", letters)
    for title, method in (("PreOrder: ", pre_order),
                          ("InOrder:  ", in_order),
                          ("PostOrder:", post_order)):
        out = []
        method(root, out)
        print(title, " ".join(out))


if __name__ == "__main__":
    main()
