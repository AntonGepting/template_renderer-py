#!/usr/bin/env python3

import sys, os, argparse
import yaml
import jinja2


# create CLI arguments
def create_args():
    parser = argparse.ArgumentParser(
                        prog='template_renderer',
                        description='rendering templates using config files with variables',
                        epilog='')

    # template
    parser.add_argument('-t', '--template',
                        type=argparse.FileType('r'),
                        help='file (default: template.md.j2)',
                        default='template.md.j2')

    # output
    parser.add_argument('-o',
                        '--output',
                        type=argparse.FileType('w'),
                        help='output file (example: output.md)')

    # input (context)
    parser.add_argument('input',
                        type=argparse.FileType('r'),
                        help='input context file (example: context.yml')

    # verbose
#    parser.add_argument('-v',
#                        '--verbose',
#                        action='store_true')

    # version
    parser.add_argument("-V",
                        "--version",
                        action='version',
                        version="%(prog)s 0.0.2")

    return parser


# use CLI arguments
def use_args(args):

    # read context from YAML
    context = yaml.load(args.input, Loader=yaml.FullLoader)

    # read template from Jinja2 template
    template = jinja2.Template(args.template.read())

    # render template with context
    result = template.render(context)

    # save in file or just print
    if args.output:
        args.output.write(result)
    else:
        print(result)


# main
if __name__ == "__main__":
    parser = create_args()
    args = parser.parse_args()
    use_args(args)
