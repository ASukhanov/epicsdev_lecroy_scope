# epicsdev_lecroy_scope. **Under development**
EPICS PVAccess server for LeCroy oscilloscopes.
Python-based EPICS PVAccess server for Tektronix MSO scopes.<br>
It is based on [p4p package](https://epics-base.github.io/p4p/) and it can run standalone on Linux, OSX, and Windows platforms.<br>

It is being tested with LeCroy WAVERUNNER 6100.

To start: ```python -m epicsdev_lecroy_scope -a192.168.124.76 -l```<br>

Control GUI:<br>
```python -m pypeto -c path_to_repository/config -f epicsScopeLecroy```<br>
