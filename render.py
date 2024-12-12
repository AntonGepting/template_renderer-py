#!/usr/bin/env python3

import sys, os, argparse
import yaml
from jinja2 import Environment, FileSystemLoader



def render_template(template_filename, context):
    path = os.path.dirname(os.path.abspath(__file__))
    template_environment = Environment(
        autoescape=False,
        # loader=FileSystemLoader(os.path.join(PATH, 'templates')),
        loader=FileSystemLoader(os.path.join(path)),
        trim_blocks=False)
    return template_environment.get_template(template_filename).render(context)


def read_context_file(context_filename):
    # open variables file
    with open(context_filename) as f:
        data = yaml.load(f, Loader=yaml.FullLoader)
        return data
        # print(data['software'])


def create_output_file(output_filename, template_filename, data):
    # create output file
    with open(output_filename, 'w') as f:
        output = render_template(template_filename, data)
        # print(output)
        f.write(output)


CONTEXT_FILE_DEFAULT = 'context.yml'
TEMPLATE_FILE_DEFAULT = 'template.md.j2'
OUTPUT_PATH_DEFAULT = 'output.md'
MAPFILE_FORMAT_HELP = 'some help string'

# create CLI arguments
def create_args():
    parser = argparse.ArgumentParser(
                        prog='jinja2_templater',
                        description='use config and templating',
                        epilog=MAPFILE_FORMAT_HELP)
    # template
    parser.add_argument('-t', '--template',
                        help='file (default: template.md.j2)',
                        default=TEMPLATE_FILE_DEFAULT)
    # output
    parser.add_argument('-o',
                        '--output',
                        help='output directory (default: output.md)',
                        default=OUTPUT_PATH_DEFAULT)

    # context
    parser.add_argument('-c',
                        '--context',
                        help='context file (default: context.yml)',
                        default=CONTEXT_FILE_DEFAULT)

    # print
    parser.add_argument('-p',
                        '--print-blocks',
                        help='print blocks parsed from file',
                        default=False,
                        action='store_true'
                        )

    # verbose
    parser.add_argument('-v',
                        '--verbose',
                        action='store_true')
    return parser


# use CLI arguments
def use_args(args):
    if args.verbose:
        print(f'reading context file {args.mapfile} ...')
    data = read_context_file(args.context)

    if args.print_blocks:

        if args.verbose:
            print('printing blocks...')

    create_output_file(args.output, args.template, data)

    if args.verbose:
        print(f'reading template file {args.input} ...')
        print(f'saving to output directory {args.output} ...')



# main
if __name__ == "__main__":
    parser = create_args()
    args = parser.parse_args()
    use_args(args)
