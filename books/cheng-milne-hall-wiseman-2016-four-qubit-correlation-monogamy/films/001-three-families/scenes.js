'use strict';

function filmHeading(title, opacity) {
  txt(title, W / 2, 220, {size: 60, fam: F.orb, align: 'center', c: C.white, a: opacity});
}

function filmLabel(label, x, y, opacity = 1, colour = C.white, size = 38) {
  txt(label, x, y, {size, fam: F.mono, align: 'center', c: colour, a: opacity});
}

SCENES.tables = scene => {
  filmHeading('THREE PARTNERS OF A', 1);
  filmLabel('A', W / 2, 360, 1, C.cyan, 64);
  ['B', 'C', 'D'].forEach((receiver, index) => {
    const center = W / 2 + (index - 1) * 420;
    const visible = at(scene, 1, 0.6, index * 0.2);
    panel(center - 155, 445, 310, 265, visible, C.cyan, `A + ${receiver}`);
    for (let entry = 0; entry < 9; entry++) {
      box(center - 70 + (entry % 3) * 50, 530 + Math.floor(entry / 3) * 48, 40, 36, C.cyan, visible);
    }
  });
  filmLabel('27 squared correlations  |  total at most 3', W / 2, 805, at(scene, 2, 0.6));
};

SCENES.rotate = scene => {
  filmHeading('ROTATE THE CENTER AXIS', 1);
  const axes = ['X', 'Y', 'Z'];
  ['B', 'C', 'D'].forEach((receiver, index) => filmLabel(receiver, W / 2 + (index - 1) * 310, 365, 1, C.cyan));
  for (let row = 0; row < 3; row++) {
    const y = 420 + row * 110;
    const visible = at(scene, 0, 0.5, row * 0.3);
    const colour = row === 0 && at(scene, 1, 0.4) > 0.5 ? C.now : C.cyan;
    filmLabel(`GROUP ${row}`, W / 2 - 550, y + 62, visible, colour, 32);
    for (let target = 0; target < 3; target++) {
      const x = W / 2 + (target - 1) * 310;
      box(x - 126, y, 252, 90, colour, visible, 2);
      filmLabel(`${axes[(row + target) % 3]} x {X,Y,Z}`, x, y + 57, visible, C.white, 28);
    }
  }
  filmLabel('Within a row: one minus sign per exchanged pair', W / 2, 815, at(scene, 2, 0.7), C.white, 32);
};

SCENES.cancel = scene => {
  filmHeading('CROSS TERMS CANCEL', 1);
  filmLabel('Qj Qk  +  Qk Qj  =  0', W / 2, 410, at(scene, 0, 0.6), C.cyan, 55);
  filmLabel('0  <=  s - s^2     =>     s <= 1', W / 2, 580, at(scene, 1, 0.6), C.white, 50);
  filmLabel('1  +  1  +  1  =  3', W / 2, 760, at(scene, 2, 0.6), C.now, 70);
};

SCENES.volume = scene => {
  filmHeading('FROM TABLES TO VOLUME', 1);
  panel(W / 2 - 550, 350, 1100, 170, at(scene, 0, 0.5), C.cyan, 'FILTER AT A');
  filmLabel('same conditional region  |  three scale factors', W / 2, 454, at(scene, 0, 0.5), C.white, 32);
  panel(W / 2 - 550, 590, 1100, 170, at(scene, 1, 0.5), C.now, 'AM-GM');
  filmLabel('v(B|A)^(2/3) + v(C|A)^(2/3) + v(D|A)^(2/3) <= 1', W / 2, 692, at(scene, 1, 0.5), C.white, 31);
  filmLabel('Ma and Zhang (2026), v2  |  Cheng et al. (2016)', W / 2, 825, at(scene, 1, 0.6), C.white, 25);
};
