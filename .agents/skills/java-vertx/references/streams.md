# Streams, messages and codecs

For ReadStream and WriteStream coordinate pause, fetch or resume with destination write queue pressure and drain signals. A full indicator alone cannot stop a producer. Handle failures on both ends and remove pending handlers on termination.

For event bus request/reply distinguish no handlers, rejected work and timeout with unknown completion. Vert.x 5.1 uses Jackson 3 when Jackson 2 is absent. Inspect the transitive Jackson 2 core and actual codec before changing exclusions, especially alongside Boot 4.1. Test type, time and numeric mapping.
