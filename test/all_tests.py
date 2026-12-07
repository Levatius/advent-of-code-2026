def test__part_1__examples(module, part_1_example):
    assert module.part_1(module.parse(part_1_example.lines)) == part_1_example.part_1


def test__part_1__actual(module, actual_lines):
    print(module.part_1(module.parse(actual_lines)))


def test__part_2__examples(module, part_2_example):
    assert module.part_2(module.parse(part_2_example.lines)) == part_2_example.part_2


def test__part_2__actual(module, actual_lines):
    print(module.part_2(module.parse(actual_lines)))
