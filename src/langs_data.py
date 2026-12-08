# generated
LANGS={
"html": {
"n": "HTML / CSS",
"c": "",
"u": "ওয়েবপেজের কাঠামো ও ডিজাইন বানাতে।",
"s": "",
"g": "<h1>শিরোনাম</h1>\n<p style=\"color:red\">লেখা</p>\n<a href=\"https://site.com\">লিংক</a>\n<ul><li>তালিকা</li></ul>\n<button onclick=\"alert('hi')\">বাটন</button>\n<style> p { color: blue; } </style>\n<!-- এটা মন্তব্য -->"
},
"js": {
"n": "JavaScript",
"c": "//",
"u": "ওয়েবসাইটকে সচল ও ইন্টারঅ্যাকটিভ করতে।",
"s": "",
"g": "let x = 5;\nconst s = \"hi\";\nif (x > 3) { console.log(\"বড়\"); }\nfor (let i = 0; i < 5; i++) { console.log(i); }\nfunction add(a, b) { return a + b; }\nconst arr = [1, 2, 3]; // মন্তব্য"
},
"ts": {
"n": "TypeScript",
"c": "//",
"u": "JavaScript-এর মতো, তবে টাইপ সহ। বড় প্রজেক্টে।",
"s": "let name: string = \"রহিম\";\nlet age: number = 20;\nconsole.log(name, age);",
"g": "let x: number = 5;\nlet s: string = \"hi\";\nfunction add(a: number, b: number): number {\n  return a + b;\n}\ninterface User { name: string; age: number }"
},
"py": {
"n": "Python",
"c": "#",
"u": "সবচেয়ে সহজ ভাষা। AI ও ডেটা সায়েন্সে জনপ্রিয়।",
"s": "",
"g": "x = 5             # সেমিকোলন লাগে না\nif x > 3:         # কোলন + ইনডেন্ট (৪ স্পেস)\n    print(\"বড়\")\nfor i in range(5):\n    print(i)\ndef add(a, b):\n    return a + b\nnums = [1, 2, 3]"
},
"java": {
"n": "Java",
"c": "//",
"u": "অ্যান্ড্রয়েড অ্যাপ ও বড় সফটওয়্যারে।",
"s": "public class Main {\n  public static void main(String[] args) {\n    System.out.println(\"Hello\");\n  }\n}",
"g": "int x = 5;\nString s = \"hi\";\nif (x > 3) { System.out.println(\"বড়\"); }\nfor (int i = 0; i < 5; i++) { System.out.println(i); }\nstatic int add(int a, int b) { return a + b; }\n// ফাইলের নাম = ক্লাসের নাম (Main.java)"
},
"c": {
"n": "C",
"c": "//",
"u": "সিস্টেম ও ভিত্তি শেখার ভাষা।",
"s": "#include <stdio.h>\n\nint main() {\n  printf(\"Hello\");\n  return 0;\n}",
"g": "int x = 5;\nif (x > 3) { printf(\"বড়\"); }\nfor (int i = 0; i < 5; i++) { printf(\"%d \", i); }\nint add(int a, int b) { return a + b; }"
},
"cpp": {
"n": "C++",
"c": "//",
"u": "গেম ও কম্পিটিটিভ প্রোগ্রামিং।",
"s": "#include <iostream>\nusing namespace std;\n\nint main() {\n  cout << \"Hello\" << endl;\n  return 0;\n}",
"g": "int x = 5;\nstring s = \"hi\";\nif (x > 3) { cout << \"বড়\"; }\nfor (int i = 0; i < 5; i++) { cout << i << endl; }\nint add(int a, int b) { return a + b; }\nvector<int> v = {1, 2, 3};"
},
"cs": {
"n": "C#",
"c": "//",
"u": "Unity গেম ও ডেস্কটপ অ্যাপ।",
"s": "using System;\n\nclass Program {\n  static void Main() {\n    Console.WriteLine(\"Hello\");\n  }\n}",
"g": "int x = 5;\nstring s = \"hi\";\nif (x > 3) { Console.WriteLine(\"বড়\"); }\nfor (int i = 0; i < 5; i++) { Console.WriteLine(i); }\nstatic int Add(int a, int b) { return a + b; }"
},
"php": {
"n": "PHP",
"c": "//",
"u": "ওয়েবসাইটের সার্ভার-সাইডে।",
"s": "<?php\n$name = \"রহিম\";\necho \"Hello \" . $name;\n?>",
"g": "$x = 5;           // ভেরিয়েবলে $ লাগে\nif ($x > 3) { echo \"বড়\"; }\nfor ($i = 0; $i < 5; $i++) { echo $i; }\nfunction add($a, $b) { return $a + $b; }\n$arr = [1, 2, 3];"
},
"rb": {
"n": "Ruby",
"c": "#",
"u": "ওয়েব (Rails) ও স্ক্রিপ্টে।",
"s": "name = \"রহিম\"\nputs \"Hello #{name}\"",
"g": "x = 5\nif x > 3\n  puts \"বড়\"\nend\n5.times do |i|\n  puts i\nend\ndef add(a, b)\n  a + b\nend"
},
"go": {
"n": "Go",
"c": "//",
"u": "দ্রুত সার্ভার ও ক্লাউড সফটওয়্যারে।",
"s": "package main\n\nimport \"fmt\"\n\nfunc main() {\n  fmt.Println(\"Hello\")\n}",
"g": "x := 5\nif x > 3 { fmt.Println(\"বড়\") }\nfor i := 0; i < 5; i++ { fmt.Println(i) }\nfunc add(a int, b int) int { return a + b }"
},
"rs": {
"n": "Rust",
"c": "//",
"u": "নিরাপদ ও দ্রুত সিস্টেম প্রোগ্রামে।",
"s": "fn main() {\n  println!(\"Hello\");\n}",
"g": "let x = 5;\nlet mut y = 10;     // বদলানো যায়\nif x > 3 { println!(\"বড়\"); }\nfor i in 0..5 { println!(\"{}\", i); }\nfn add(a: i32, b: i32) -> i32 { a + b }"
},
"swift": {
"n": "Swift",
"c": "//",
"u": "iPhone/iPad অ্যাপে।",
"s": "import Foundation\n\nprint(\"Hello\")",
"g": "let x = 5        // ধ্রুব\nvar y = 10       // বদলানো যায়\nif x > 3 { print(\"বড়\") }\nfor i in 0..<5 { print(i) }\nfunc add(_ a: Int, _ b: Int) -> Int { return a + b }"
},
"kt": {
"n": "Kotlin",
"c": "//",
"u": "অ্যান্ড্রয়েড অ্যাপে।",
"s": "fun main() {\n  println(\"Hello\")\n}",
"g": "val x = 5        // ধ্রুব\nvar y = 10       // বদলানো যায়\nif (x > 3) { println(\"বড়\") }\nfor (i in 0..4) { println(i) }\nfun add(a: Int, b: Int): Int { return a + b }"
},
"sql": {
"n": "SQL",
"c": "--",
"u": "ডাটাবেস থেকে তথ্য আনা ও রাখতে।",
"s": "SELECT name, age\nFROM users\nWHERE age > 18;",
"g": "CREATE TABLE users (id INT, name TEXT, age INT);\nINSERT INTO users VALUES (1, 'রহিম', 20);\nSELECT * FROM users WHERE age > 18;\nUPDATE users SET age = 21 WHERE id = 1;\nDELETE FROM users WHERE id = 1;"
},
"sh": {
"n": "Bash",
"c": "#",
"u": "টার্মিনাল/লিনাক্সের কাজ অটোমেট করতে।",
"s": "#!/bin/bash\nname=\"রহিম\"\necho \"Hello $name\"",
"g": "x=5             # = এর দুই পাশে স্পেস নয়\nif [ $x -gt 3 ]; then echo \"বড়\"; fi\nfor i in 1 2 3; do echo $i; done\nadd() { echo $(($1 + $2)); }"
}
}
EU={
"html": "Build the structure and design of web pages.",
"js": "Make websites alive and interactive.",
"ts": "Like JavaScript but with types. Good for big projects.",
"py": "The easiest language. Popular in AI and data science.",
"java": "Android apps and large software.",
"c": "A language for learning system-level basics.",
"cpp": "Games and competitive programming.",
"cs": "Unity games and desktop apps.",
"php": "The server side of websites.",
"rb": "Web (Rails) and scripting.",
"go": "Fast servers and cloud software.",
"rs": "Safe, fast systems programming.",
"swift": "iPhone/iPad apps.",
"kt": "Android apps.",
"sql": "Reading and storing data in databases.",
"sh": "Automating terminal/Linux tasks."
}
GP=[
[
"এটা মন্তব্য",
"this is a comment"
],
[
"মন্তব্য",
"comment"
],
[
"শিরোনাম",
"Heading"
],
[
"লেখা",
"Text"
],
[
"লিংক",
"Link"
],
[
"তালিকা",
"List"
],
[
"বাটন",
"Button"
],
[
"বড়",
"big"
],
[
"ধ্রুব",
"constant"
],
[
"বদলানো যায়",
"can change"
],
[
"সেমিকোলন লাগে না",
"no semicolon needed"
],
[
"কোলন + ইনডেন্ট (৪ স্পেস)",
"colon + indent (4 spaces)"
],
[
"ভেরিয়েবলে $ লাগে",
"variables need $"
],
[
"ফাইলের নাম = ক্লাসের নাম",
"file name = class name"
],
[
"= এর দুই পাশে স্পেস নয়",
"no spaces around ="
],
[
"রহিম",
"Rahim"
]
]
START={
"html": "<h1 style=\"color:tomato\">হ্যালো!</h1>\n<button onclick=\"alert('ক্লিক!')\">ক্লিক করো</button>",
"js": "for (let i = 1; i <= 5; i++) {\n  console.log(\"সংখ্যা: \" + i);\n}",
"py": "for i in range(1, 6):\n    print(\"সংখ্যা:\", i)"
}
