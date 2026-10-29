"""Which e-qanun corpus the Azerbaijan scripts work on.

    laws     (default)  Constitution, referendum acts, constitutional laws, codes and laws
                                                       -> lexifina/azerbaijan-law,     az/national/acts
    sublaws             presidential decrees, Cabinet of Ministers decisions and the normative acts of central
                        executive bodies               -> lexifina/azerbaijan-sublaws, az/national/sublaws

Every script takes `--set sublaws`; it is passed on to child processes in the environment variable AZERBAIJAN_SET, so
the parser's worker processes read the same cache (.cache-sublaws). With the default, every script behaves exactly as
before.
"""
import os
import sys

NAME = os.environ.get('AZERBAIJAN_SET', 'laws')


def from_argv() -> str:
    """Read `--set NAME` from the command line (before argparse runs) and export it for child processes."""
    global NAME, SUBLAWS
    argv = sys.argv
    for i, a in enumerate(argv):
        if a == '--set' and i + 1 < len(argv):
            NAME = argv[i + 1]
            del argv[i:i + 2]
            break
        if a.startswith('--set='):
            NAME = a.split('=', 1)[1]
            del argv[i]
            break
    if NAME not in ('laws', 'sublaws'):
        sys.exit(f'unknown set {NAME!r}: laws or sublaws')
    os.environ['AZERBAIJAN_SET'] = NAME
    SUBLAWS = NAME == 'sublaws'
    return NAME


SUBLAWS = NAME == 'sublaws'
# Read at import, so module-level paths (CACHE) see it.
from_argv()
