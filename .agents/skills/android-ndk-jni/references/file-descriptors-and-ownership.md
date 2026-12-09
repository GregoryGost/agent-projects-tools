# Android FD ownership

- ParcelFileDescriptor.getFd borrows a descriptor while wrapper owns it; detachFd relinquishes wrapper ownership and caller must close the raw FD; dup creates independently closeable descriptor sharing the underlying open file description; adoptFd takes ownership. Do not detach a reliable-close/error-signaling descriptor when creator expects that protocol.

- Write the exact transfer point and failure contract for every boundary (e.g. accepted only on successful native start, or consumes on entry); close on the original side if transfer did not occur. If duplicated, close both owners' own descriptors. Do not reconstruct ownership from integer equality.

- Quiesce I/O and callbacks before close/reuse; closing an FD in another thread is not a portable cancellation guarantee. Use a defined wakeup/drain protocol and avoid retrying close on reused integer. Apply close-on-exec policy when relevant.

- Test duplicate/transfer failure, cancellation before/after acceptance, repeated sessions and FD reuse; inspect actual descriptor count and ownership traces without dumping unrelated data.

## Primary sources

- https://developer.android.com/reference/android/os/ParcelFileDescriptor
- https://developer.android.com/ndk/guides/jni-tips
- https://man7.org/linux/man-pages/man2/close.2.html
- https://man7.org/linux/man-pages/man2/dup.2.html
