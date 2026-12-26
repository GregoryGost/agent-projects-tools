# Deadlines, bodies and shutdown

Distinguish total call timeout from idle read, connection acquisition, handshake and connection establishment. Apply remaining budget across redirects, retries and streaming. Check HTTP/2 stream capacity separately from socket count. Do not propagate credentials to a changed authority without authorization.

Close OkHttp responses and JDK streaming bodies. With WebClient consume or release every branch and bound error decoding. When using pooled buffers follow their ownership contract. Test cancellation with pending reads. Reuse shared clients and let their actual owner close pools, dispatchers and executors.
