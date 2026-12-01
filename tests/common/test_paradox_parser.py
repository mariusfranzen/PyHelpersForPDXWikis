import pytest

from common.paradox_parser import QuestionmarkEqualsWorkaround, Tree


class TestSmallClasses:
    def test_QuestionmarkEqualsWorkaround_apply_to_string_works(self):
        assert QuestionmarkEqualsWorkaround().apply_to_string('x ?= y') == 'x = y'

class TestTreeUpdate:
    def test_key_only_in_other_gets_added(self):
        tree = Tree({'test1': 1})
        tree.update(Tree({'test2': 2}))
        assert tree.dictionary == { 'test1': 1, 'test2': 2 }

    def test_two_scalars_other_wins(self):
        tree = Tree({'color': 'red'})
        tree.update(Tree({'color': 'blue'}))
        assert tree.dictionary == { 'color': 'blue' }

    def test_other_has_none_for_existing_key_old_value_stays(self):
        tree = Tree({'color': 'red'})
        tree.update(Tree({'color': None}))
        assert tree.dictionary == { 'color': 'red' }

    def test_two_trees_merge_recursively(self):
        tree = Tree({
            'catholic': Tree({
                'color': 'red',
                'modifiers': Tree({'a': 1}),
            })
        })
        tree.update(Tree({
            'catholic': Tree({
                'color': 'blue',
                'modifiers': Tree({'b': 2}),
            })
        }))

        assert tree.to_dict() == {
            'catholic': {
                'color': 'blue',
                'modifiers': {'a': 1, 'b': 2},
            }
        }

    def test_level_1_merges_top_level_and_overwrites_below(self):
        tree = Tree({
            'catholic': Tree({
                'holy_site': 'rome',
                'modifiers': Tree({'a': 1}),
            })
        })
        tree.update(Tree({
            'catholic': Tree({
                'modifiers': Tree({'b': 2}),
            })
        }), overwrite_duplicate_keys_at_level=1)

        assert tree.to_dict() == {
            'catholic': {
                'holy_site': 'rome',
                'modifiers': {'b': 2},
            }
        }

    @pytest.mark.parametrize('old, new, expected', [
        ([1], [2], [1, 2]),
        ([1], 2, [1, 2]),
        (1, [2], [2, 1]),
    ])
    def test_lists_are_combined(self, old, new, expected):
        tree = Tree({'a': old})
        tree.update(Tree({'a': new}))
        assert tree.dictionary == {'a': expected}

    def test_scalar_and_tree_raise_exception(self):
        tree = Tree({'a': 1})
        with pytest.raises(Exception, match='mismatching types'):
            tree.update(Tree({'a': Tree({'b': 2})}))

