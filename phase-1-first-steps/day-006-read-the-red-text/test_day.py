"""Day 6: Read the Red Text."""


def test_quiz_message_a(load):
    quiz = load("quiz.py")
    assert quiz.a_kind == "NameError", "the kind of error is the first word of the last line"
    assert quiz.a_line == 7, "the line number comes after the name of the file"
    assert quiz.a_right_name == "fines", "Python makes a suggestion at the end of the last line"


def test_quiz_message_b(load):
    quiz = load("quiz.py")
    assert quiz.b_kind == "ValueError", "the kind of error is the first word of the last line"
    assert quiz.b_line == 4, "the line number comes after the name of the file"
    assert quiz.b_typed == "nine", "the text that int() couldn't read is at the end of the last line"


def test_fix_syntax(run):
    assert run("fix_syntax.py").ok().lines == ["We expect KES 6,000"]


def test_fix_name(run):
    assert run("fix_name.py").ok().lines == ["Late fines: KES 150"]


def test_fix_type(run):
    assert run("fix_type.py").ok().lines == ["In the box: KES 6050"]


def test_fix_value(run):
    assert run("fix_value.py").ok().lines == ["Halima still owes KES 6,600"]


def test_kata_one_after_the_other(run, change):
    assert run("kata.py").ok().lines == ["Kevin pays:", "KES 550"]
    change("kata.py", "late_fine", 100)
    assert run("kata.py").ok().lines == ["Kevin pays:", "KES 600"], "with a fine of 100. Let the program add it up"
