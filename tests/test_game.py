"""Tests every game gets for nothing: the self-test's checks, every
screen drawn wide and upright, the player's moves and attacks through
the screen, saving and loading, computer games played out, and a fuzz
of random keys and taps.  GROGNARD_GAME names the game (the first one
otherwise); GROGNARD_FUZZ the number of fuzzed games."""

import os
import random
import unittest

import util
from grognard import play_out
from grognard.game import Game, Dialog, TitleMode, Charts, DropMenu
from grognard.hexgrid import hid
from grognard.sound import Silent

NAME = os.environ.get('GROGNARD_GAME') or util.games()[0]
GD = util.load(NAME)
FUZZ = int(os.environ.get('GROGNARD_FUZZ', '3'))


class Checks(unittest.TestCase):
    def test_selftest(self):
        from grognard.rules import Engine
        e = Engine(GD, seed=1)
        self.assertEqual(e.board.problems, [])
        for u in e.units.values():
            for h in ([u.hex] if u.hex else []) + u.entry:
                self.assertTrue(e.board.on_map(h), '%s at %s' % (u.id,
                                                                 hid(h)))
        for s in e.side_ids:
            if getattr(GD, 'SUPPLY', {}).get(s):
                self.assertTrue(e.supply_sources(s)[0])

    def test_music(self):
        """A game's tunes render, its MOOD names one of them, and the
        menu and the M key turn the music off and on."""
        from grognard import sound
        music = getattr(GD, 'MUSIC', None)
        if not music:
            return
        for name, tune in music.items():
            self.assertTrue(sound.render_tune(tune), name)
        g = util.new_game(GD)
        self.assertIn(g.mood(), music)
        g.sound.music_on = True
        g.key('m')
        self.assertFalse(g.sound.music_on)
        g.key('m')
        self.assertTrue(g.sound.music_on)

    def test_computer_games(self):
        for seed in (11, 12):
            e = play_out(GD, seed=seed)
            self.assertTrue(e.over)
            self.assertTrue(e.result)


class Screens(unittest.TestCase):
    def test_title_and_every_zoom(self):
        g = util.new_game(GD, side=None)
        g.modes.append(TitleMode())
        s = g.frame()
        self.assertEqual((s.w, s.h), (640, 480))
        g.pop()
        for z in range(3):
            g.view.set_zoom(z)
            g.frame()
        g.portrait = True
        s = g.frame()
        self.assertEqual((s.w, s.h), (360, 640))

    def test_menus_and_dialogs(self):
        g = util.new_game(GD, side=GD.SIDES[0]['id'])
        for i in range(len(g.menus())):
            g.open_menu(i)
            self.assertIsInstance(g.mode, DropMenu)
            g.frame()
            g.key('esc')
        for show in (g.show_help, g.show_log, g.show_score,
                     g.show_turn_track, g.show_about, g.show_charts):
            show()
            g.frame()
            g.key('esc')
            self.assertIs(g.mode, g.play, show.__name__)
        g.show_charts()
        self.assertIsInstance(g.mode, Charts)

    def test_leaving_at_the_title_keeps_the_saved_game(self):
        g = util.new_game(GD, side=GD.SIDES[0]['id'])
        g.save_on_leaving()
        with open(g.save_path) as fh:
            saved = fh.read()
        g2 = Game(GD, Silent(), save_path=g.save_path, seed=2)
        g2.save_on_leaving()                # looked at, and closed again
        g2.show_help()
        g2.save_on_leaving()
        with open(g.save_path) as fh:
            self.assertEqual(fh.read(), saved)

    def test_a_unit_lost_as_the_computer_moves_it(self):
        g = util.new_game(GD)
        u = [u for u in g.e.alive(g.e.side) if u.hex][0]

        def move(unit, h):
            unit.hex, unit.status = None, 'dead'
        g.e.move = move
        self.assertTrue(g.play.perform(None, ('move', u.id, u.hex)))
        g.frame()

    def test_sides_dialog_done_closes_it(self):
        g = util.new_game(GD, side=GD.SIDES[0]['id'])
        first = GD.SIDES[0]['id']
        was = g.controllers[first]

        def tap_button(value):
            g.frame()
            for x0, y0, x1, y1, v in g.mode.rects:
                if v == value:
                    g.tap((x0 + x1) // 2, (y0 + y1) // 2)
                    return
            self.fail('no %r button' % (value,))
        g.choose_sides()
        tap_button(first)
        self.assertNotEqual(g.controllers[first], was)
        self.assertIsInstance(g.mode, Dialog)
        tap_button('_done')
        self.assertIs(g.mode, g.play)

    def test_every_widget(self):
        from grognard.widgets import WIDGETS, Layout
        g = util.new_game(GD, side=GD.SIDES[1]['id'])

        class All:
            PANELS = dict(right=list(WIDGETS), bottom=['unit', 'orders',
                                                       'log'])
        save = getattr(GD, 'PANELS', None)
        GD.PANELS = All.PANELS
        try:
            for portrait in (False, True):
                g.layout = Layout(g, portrait)
                g.portrait = portrait
                g.view.set_rect(g.layout.map)
                s = g.render()
                for wd, r in g.layout.items:
                    wd.tap(g, r[0] + r[2] // 2, r[1] + r[3] // 2, r)
                    while g.mode is not g.play:
                        g.key('esc')
                g.render()
        finally:
            if save is None:
                del GD.PANELS
            else:
                GD.PANELS = save
        del s


class Smooth(unittest.TestCase):
    def test_every_screen_with_smooth_text(self):
        """With a window that measures text (as Tk and Kivy do), every
        screen records its text instead of drawing it."""
        from grognard import font
        g = util.new_game(GD, side=GD.SIDES[0]['id'])
        g.measure = lambda s, scale: len(s) * 6 * scale
        self.addCleanup(font.set_metrics, None)
        s = g.frame()
        self.assertTrue(s.texts)
        for show in (g.show_help, g.show_charts, g.show_score):
            show()
            self.assertTrue(g.frame().texts)
            g.key('esc')
        for z in range(3):
            g.view.set_zoom(z)
            g.frame()
        g.portrait = True
        g.frame()
        g.toggle_text()
        self.assertIsNone(g.frame().texts)
        g.toggle_text()


class Playing(unittest.TestCase):
    def setUp(self):
        self.side = GD.ORDER[0] if hasattr(GD, 'ORDER') else \
            GD.SIDES[0]['id']
        self.g = util.new_game(GD, side=self.side, seed=3)

    def tap_hex(self, h):
        g = self.g
        g.view.show(h)
        g.tap(*g.view.to_screen(h))

    def test_move_undo_attack(self):
        g = self.g
        e = g.e
        self.assertEqual(e.side, self.side)
        # a unit that can move and is on top of its stack (in Pickett's
        # Charge only the guns can, on turn 1)
        movers = [u for u in e.alive(self.side) if u.mp > 0 and
                  g.play.stack_at(u.hex)[0] is u]
        u = movers[0]
        self.tap_hex(u.hex)
        self.assertEqual(g.play.sel, [u.id])
        reach = g.play.reach
        self.assertTrue(reach)
        # somewhere it can go that meets nobody: then undo it
        start = u.hex
        quiet = [h for h in reach if h not in e.enemy_zoc(u.side) and
                 h not in e.enemy_hexes(u.side)]
        if quiet:
            before = set(e.visible(self.side))
            self.tap_hex(quiet[0])
            self.assertEqual(u.hex, quiet[0])
            if set(e.visible(self.side)) == before:
                g.key('u')
                self.assertEqual(u.hex, start)
        g.key('e')
        self.assertEqual(e.phase, 'combat')
        ts = sorted(e.targets())
        if ts:
            self.tap_hex(ts[0])
            self.assertEqual(g.play.target, ts[0])
            o = g.play.planned_odds()
            g.frame()
            if o['final'] >= 0:
                g.key('a')
                self.assertIn(ts[0], e.hit)
                while isinstance(g.mode, Dialog):
                    g.key('enter')
                g.key('s')          # stay, if there was a choice
        while e.side == self.side and not e.over:   # any later phases
            g.key('e')
            while isinstance(g.mode, Dialog):
                g.key('enter')
        self.assertNotEqual(e.side, self.side)
        # the computer takes its turn
        for _ in range(3000):
            g.update(0.1)
            while isinstance(g.mode, Dialog) and not e.over:
                g.key('enter')
            if e.side == self.side or e.over:
                break
        self.assertTrue(e.side == self.side or e.over)

    def test_tap_friend_after_move_selects_it(self):
        """Right after a move, tapping a friend picks it up rather than
        moving onto it; picking the mover afresh lets it stack there."""
        g = self.g
        e = g.e
        p = g.play
        for u in [u for u in e.alive(self.side) if u.mp > 0]:
            self.tap_hex(u.hex)
            if p.sel != [u.id] or not p.reach:
                continue
            for q in p.reach:
                if q in e.enemy_zoc(u.side) or q in e.enemy_hexes(u.side) \
                        or e.at(q):
                    continue
                vis = set(e.visible(self.side))
                self.tap_hex(q)
                if u.hex != q or set(e.visible(self.side)) != vis:
                    break               # met someone: no undo
                friends = [h for h in (p.reach or ())
                           if p.stack_at(h, u.side)]
                if friends:
                    f = friends[0]
                    self.tap_hex(f)
                    self.assertEqual(u.hex, q)
                    self.assertNotIn(u.id, p.sel)
                    self.assertEqual(p.sel, [p.stack_at(f, u.side)[0].id])
                    g.key('esc')
                    self.tap_hex(q)
                    self.assertEqual(p.sel, [u.id])
                    self.tap_hex(f)
                    self.assertEqual(u.hex, f)
                    return
                g.key('u')
                if p.sel != [u.id]:
                    break
        self.skipTest('no move that ends next to a friend')

    def test_stack_strip(self):
        """Selecting a stack shows all its units in a strip, and tapping
        one there selects it."""
        g = self.g
        e = g.e
        stacks = [h for h, us in e.where().items()
                  if len(g.play.stack_at(h)) > 1]
        if not stacks:
            self.skipTest('no stacks at the start')
        h = stacks[0]
        self.tap_hex(h)
        us, r = g.play.strip()
        self.assertEqual({u.id for u in us},
                         {u.id for u in g.play.stack_at(h)})
        g.frame()
        x, y, w, hh = r
        last = us[-1]
        g.tap(x + 4 + (len(us) - 1) * g.play.STRIP_STEP + 3, y + hh // 2)
        self.assertEqual(g.play.sel, [last.id])
        self.assertEqual([u.id for u in g.play.strip()[0]],
                         [u.id for u in us])       # the order holds

    def test_save_and_load(self):
        g = self.g
        g.key('e')
        g.save()
        turn, side, phase = g.e.turn, g.e.side, g.e.phase
        g2 = util.new_game(GD, side=self.side)
        g2.save_path = g.save_path
        self.assertTrue(g2.load())
        self.assertEqual((g2.e.turn, g2.e.side, g2.e.phase),
                         (turn, side, phase))
        self.assertEqual({u.id: u.hex for u in g2.e.units.values()},
                         {u.id: u.hex for u in g.e.units.values()})


class Fuzz(unittest.TestCase):
    def test_fuzz(self):
        """Random keys and taps, wide and upright, never crash."""
        keys = ['up', 'down', 'left', 'right', 'enter', 'space', 'esc', 'n',
                'u', 'e', 'a', 's', 'tab', '+', '-', '?', 'l', 't', 'g', 'p',
                'c', 'k']
        for run in range(FUZZ):
            rng = random.Random(run)
            g = util.new_game(GD, side=rng.choice(
                [None] + [s['id'] for s in GD.SIDES]), seed=run)
            for step in range(400):
                r = rng.random()
                if r < 0.45:
                    g.tap(rng.randrange(g.layout.W),
                          rng.randrange(g.layout.H))
                elif r < 0.85:
                    k = rng.choice(keys)
                    if k == 'esc' and isinstance(g.mode, TitleMode):
                        continue
                    g.key(k)
                elif r < 0.9:
                    g.portrait = not g.portrait
                else:
                    g.update(0.5)
                if g.quit:
                    break
                if step % 25 == 0:
                    g.frame()
            g.frame()


if __name__ == '__main__':
    unittest.main()
