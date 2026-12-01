from common.paradox_parser import QuestionmarkEqualsWorkaround


class TestSmallClasses:
    def test_QuestionmarkEqualsWorkaround_apply_to_string_works(self):
        assert QuestionmarkEqualsWorkaround().apply_to_string('x ?= y') == 'x = y'
