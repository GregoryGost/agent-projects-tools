# Allocated memory and failure handling

- Record who allocates, owns, borrows, transfers and frees each allocation, including the correct allocator family/module and lifetime of derived pointers. Check every success and failure path.
- Compute counts, capacities, header overhead and alignment with checked arithmetic before allocation. Allocate sizeof *ptr times a validated count; handle zero-length requests explicitly. calloc gives zeroed bytes, not a promise of every type's semantic zero initialization.
- Test allocation results before use. For nonzero growth, retain the original pointer until realloc succeeds; on failure the original allocation remains owned. On success invalidate all aliases and publish new capacity only after success. Handle zero requested size deliberately with free or a contractually empty representation; realloc(nonnull, 0) is UB in C23 and older editions differ.
- Example for an existing owned array and nonzero count (error status and types are illustrative; match the actual API):
  ~~~c
  if (count > SIZE_MAX / sizeof *items) {
      return SIZE_ERROR;
  }
  item_t *next = realloc(items, count * sizeof *items);
  if (next == NULL) {
      return ALLOCATION_ERROR;
  }
  items = next;
  ~~~
  This fragment assumes a live realloc-compatible allocation or NULL, count > 0, and a valid owner. Update the caller-visible owner and capacity consistently; not a standalone API.
- Match malloc/calloc/realloc/aligned_alloc to compatible free; do not mix platform aligned allocators or CRT heaps with unrelated free. Check aligned_alloc restrictions in the selected edition/implementation.
- Free an owned allocation exactly once after all uses end; free(NULL) is permitted. Clearing an owner variable is not a fix for aliases. No use of freed/uninitialized pointers or non-base pointers with free.
- Ensure partial initialization rollback and allocation failure preserve specified output and existing state. Do not automatically add allocator abstractions, arenas, pools or reference counting. Prefer existing test seams when testing failure.
- Consult CERT MEM, INT and ARR and selected libc contracts via official-sources.md.
