# Typography provenance

## Status

The experimental Ikigai Signature display fonts are excluded from this public repository pending confirmation of source-artwork and distribution rights. No license to those fonts is granted by this document. Noto Sans is distributed separately under the license in the control-center fonts directory.

## Recorded build process

- Hebrew: the project used an approved typography board as the input for tracing with Potrace and building a font with FontTools. Editable SVG outlines and a Unicode mapping were retained. The SVG rebuild script uses the existing TTF as its base.
- Latin: the project defined A–Z and a–z centerlines in a Python script and generated outlines with FontTools. Editable centerline and outline SVGs can be exported from the source.
- Both are experimental display fonts. Additional character coverage, spacing and visual review remain open.

## Evidence to retain privately

Keep the original board, creation history, source scripts, SVGs, font binaries, version identifiers, SHA-256 checksums and any permissions. Record the origin and rights holder of the board, human contributions and any third-party inputs. Approval of a visual design alone does not establish distribution rights.

## Release checklist

1. Verify the rights to use, modify and distribute the source artwork and derived font files.
2. Review third-party inputs and record their licenses.
3. Obtain a signed or otherwise documented authorization from the appropriate rights holder where needed.
4. Select a font license only once the rights are established. Include its required notices with any release.
5. Keep private source evidence and personal contact details out of this public repository.

A provenance record documents the process. It does not by itself establish copyright ownership or guarantee clearance.
