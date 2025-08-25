from tree_sitter import Language

Language.build_library(
  # 📦 Tên file thư viện đầu ra
  'build/my-languages.so',

  # 📂 Danh sách các thư mục chứa ngữ pháp
  [
    '/home/bt/tree-sitter-c',  # bạn có thể thêm nhiều ngôn ngữ khác ở đây
    '/home/bt/tree-sitter-java', 
    '/home/bt/tree-sitter-cpp', 
  ]
)
