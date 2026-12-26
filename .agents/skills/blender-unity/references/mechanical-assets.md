# Machinery and reimport

- Record the actual 6000.3.x importer, file revision, unit and axis settings, hierarchy handling, baked transforms and normal/tangent policy. Trace a known world span, an off-centre hinge and an asymmetric child through parent and object spaces. Check direction of positive travel and mirrored occurrences.
- Compare CAD-derived feature sections before and after mesh conversion and import. Inspect holes, fillets, small gaps, triangle winding, tangent splits, material remaps and LOD selection. Verify under delivered scale and compression. Mesh optimization can change indices.
- Check stable object references, attachment points, prefab overrides and animation bindings after reimport. Inspect both rest transforms and representative combined poses. Keep baked displacement and runtime movement from being applied twice.
- Validate colliders, trigger regions, pivot placement and runtime simulation with the relevant Unity owner. Visual overlap does not establish a physics contact. If the recipient is unavailable, state that asset preparation alone was checked.
