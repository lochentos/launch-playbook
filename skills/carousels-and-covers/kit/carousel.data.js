// Example carousel: 4 cards teaching one workflow. Copy this file per carousel and rewrite the content.
// Lane kinds: problem (ink), fix (accent), field (accent_2), soft (accent_3 with strong bars). *word* = italic stress.
// picture: { src, after (swipe card), frames: 'fr/A_%04d.jpg', fps, count, afterSeq: { frames, fps, count } }
// callouts: [{ dot: [u, v], elbow: [u, v], pill: [u0, u1, v0, v1], html, bg, t0 }] as shares of the picture box.
window.CAROUSEL = {
  series: 'Acme workflow',
  cta: 'Try it on your own clip. Link in the comments.',
  cards: [
    {
      title: 'Your take is great. The *sound* is not.',
      picture: { src: 'assets/example-before.jpg' },
      callouts: [{ dot: [0.35, 0.55], elbow: [0.5, 0.3], pill: [0.52, 0.9, 0.22, 0.38], html: 'Unwanted noise', bg: 'white', t0: 0.9 }],
      ui: { header: 'Your clip', chip: 'Any video', icon: 'bars' },
      lanes: [{ label: 'Dialogue', kind: 'soft', speech: true, chip: 'As recorded' }, { label: 'Noise', kind: 'problem', chip: 'Added anyway' }],
      eyebrow: ['Why', 'One take holds everything, so one bad layer spoils the whole clip.'],
      duration: 7,
    },
    {
      number: '01', headline: 'Re-shooting costs the whole day.',
      picture: { src: 'assets/example-before.jpg' },
      ui: { header: 'Your options', chip: 'Today', icon: 'redo' },
      lanes: [{ label: 'Re-shoot', kind: 'problem', chip: 'Hours' }, { label: 'Mute it', kind: 'problem', chip: 'Loses the take' }],
      eyebrow: ['Why', 'The usual fixes throw away the part you liked.'],
      duration: 6,
    },
    {
      number: '02', headline: 'Run it through *Acme Studio*.',
      picture: { src: 'assets/example-before.jpg', after: 'assets/example-after.jpg' },
      swipe: { at: 3.0 },
      ui: { header: 'Acme Studio', chip: 'In your editor', icon: 'spark' },
      lanes: [{ label: 'Dialogue', kind: 'soft', speech: true }, { label: 'Noise', kind: 'problem' }],
      lanesAfter: [{ label: 'Dialogue', kind: 'soft', speech: true, chip: 'Kept' }, { label: 'Clean', kind: 'fix', chip: 'Fixed' }],
      eyebrow: ['How', 'Drop the clip in, keep the take, fix only the layer that is wrong.'],
      duration: 8,
    },
    {
      number: '03', headline: 'Same take. Finished clip.',
      picture: { src: 'assets/example-after.jpg' },
      ui: { header: 'Your scene', chip: 'Ready to post', icon: 'check' },
      lanes: [{ label: 'Dialogue', kind: 'soft', speech: true, chip: 'Kept' }, { label: 'Sound', kind: 'fix', chip: 'Fixed' }],
      eyebrow: ['Result', 'The take you liked, with the problem gone.'],
      duration: 8,
    },
  ],
};
