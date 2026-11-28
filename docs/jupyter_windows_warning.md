# Windows Jupyter and pyzmq Event-Loop Warning

## Reproduction and versions

The warning was reproduced by executing all three notebooks with Jupyter nbconvert on Windows and Python 3.11.9. The working and clean verification environments use the project-pinned NumPy 2.4.6, pandas 3.1.0, scikit-learn 1.9.1, JupyterLab 4.6.5, and ipykernel 6.31.0; the relevant installed async stack is pyzmq 27.2.0 and Tornado 6.6. The warning occurs when pyzmq's asyncio integration encounters the Windows Proactor loop, which does not implement `add_reader`; pyzmq uses Tornado's compatibility selector thread when Tornado 6.1 or newer is available. This behavior is described in the [pyzmq issue discussing the warning](https://github.com/zeromq/pyzmq/issues/1830) and the [pyzmq changelog](https://github.com/zeromq/pyzmq/blob/main/docs/source/changelog.md).

At review time, `pip index versions pyzmq` reported 27.2.0 as the newest available release, matching the environment. The [PyPI release history](https://pypi.org/project/pyzmq/) lists 27.2.0 (released 2026-08-20). No newer pyzmq upgrade was available, and no dependency changes were made for this warning.

## Outcome and workaround

Notebook execution completes successfully despite the warning. The compatibility thread is a Jupyter/async event-loop implementation detail; it does not change the deterministic data calculations or saved notebook results in this project. The warning is not a notebook cell error.

Keep the current dependency set and allow pyzmq to register its Tornado selector thread. Avoid setting a process-wide `WindowsSelectorEventLoopPolicy` solely to silence the message: it changes event-loop policy for the whole process, and no project-specific benefit was observed. No unverified workaround or warning suppression was added.
