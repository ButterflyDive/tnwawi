# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import _thread


class Thread:
    def __init__(self, group=None, target=None, name=None, args=(), kwargs=None):
        self.target = target
        self.args = args
        self.kwargs = {} if kwargs is None else kwargs

    def start(self):
        _thread.start_new_thread(self.run, ())

    def run(self):
        self.target(*self.args, **self.kwargs)


__version__ = '0.1.0'
