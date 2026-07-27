import os

from bubbletools._js import bubble_to_dir


BUBBLE_FILE = os.path.join(os.path.dirname(__file__), '../../bubbles/basic.bbl')


def test_bubble_to_directory(tmpdir):
    output_dir = str(tmpdir.join('site'))

    bubble_to_dir(BUBBLE_FILE, output_dir)

    assert os.path.isfile(os.path.join(output_dir, 'index.html'))
    assert os.path.isfile(os.path.join(output_dir, 'js/graph.js'))


def test_bubble_to_html(tmpdir):
    output_file = str(tmpdir.join('graph.html'))

    bubble_to_dir(BUBBLE_FILE, output_file)

    with open(output_file) as generated:
        assert '<script>' in generated.read()