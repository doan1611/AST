def generate_ast(parser, file_path):
    with open(file_path, 'rb') as f:
        source_code = f.read()

    tree = parser.parse(source_code)
    root_node = tree.root_node

    return root_node, source_code  # 👈 Trả về cả source_code
