"""Spike proof: the Bazel-built granian._granian extension loads.

Success criterion for the granian-with-ASGI-TLS-extension integration spike:
importing ``granian`` resolves the locally compiled Rust extension (version
2.7.5, our fork) rather than the PyPI wheel (2.7.2/2.7.3), and the symbols the
Python package imports from ``_granian`` are present.
"""

import granian
from granian import _granian


def test_local_extension_is_loaded() -> None:
    # __version__ comes from the compiled Rust extension; 2.7.5 is our fork's
    # base and is the discriminator vs the wheel.
    assert _granian.__version__ == "2.7.5"
    assert granian.__version__ == _granian.__version__


def test_expected_native_symbols_present() -> None:
    for symbol in ("WorkerSignal", "WorkerSignalSync", "CallbackScheduler"):
        assert hasattr(_granian, symbol), symbol
