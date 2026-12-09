// Example feature launch cover. Cards sit around the centre (x, y, w in 1920x1080 px); each shows one part of the
// feature working on real content: lanes, rows (a list with chips) or pills. corners = the motion cover's captions,
// one per card, in order. For a partner case study cover, replace kicker/title with
//   lockup: { partner: 'assets/partner-wordmark.svg', partnerScale: 0.75 }   (logo x partner wordmark, nothing else in the centre)
window.COVER = {
  kicker: 'Now inside your editor',
  title: ['Acme Studio', 'fixes the take.'],
  titleSize: 132,
  cards: [
    { x: 90, y: 90, w: 520, header: 'Your clip', chip: 'Any video', icon: 'bars',
      lanes: [{ label: 'Dialogue', kind: 'soft', speech: true, chip: 'Kept' }, { label: 'Noise', kind: 'problem' }], laneH: 60 },
    { x: 1330, y: 110, w: 500, header: 'Fixes', chip: 'One click', icon: 'spark',
      rows: [{ text: 'Remove background noise', chip: 'On' }, { text: 'Level the dialogue', chip: 'On' }, { text: 'Keep the original take', chip: 'Always' }] },
    { x: 110, y: 760, w: 520, header: 'Export', chip: 'Your format', icon: 'file', pills: ['MP4', 'WAV', 'Project file'] },
    { x: 1300, y: 740, w: 540, header: 'Result', chip: 'Ready to post', icon: 'check',
      lanes: [{ label: 'Dialogue', kind: 'soft', speech: true, chip: 'Kept' }, { label: 'Sound', kind: 'fix', chip: 'Fixed' }], laneH: 60 },
  ],
  corners: [
    { headline: ['Keep the take', 'you *liked*.'], sub: 'Only the broken layer changes.' },
    { headline: ['One click,', '*three* fixes.'], sub: 'Noise, levels, and nothing else.' },
    { headline: ['Export to', 'your *format*.'], sub: 'Straight back into the edit.' },
    { headline: ['Ready to', '*post*.'], sub: 'The same clip, finished.' },
  ],
  end: { product: 'Acme Studio', line: 'Live now in your editor', url: 'acme.example/studio' },
};
