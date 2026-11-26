// =============================================================================
// REGNUM: AUDIO MANAGER (Open Source Lichess FIDE + Kenney CC0 Audio Datasets)
// =============================================================================

export class AudioManager {
  constructor() {
    this.sfxEnabled = true;
    this.bgmEnabled = false;

    // Load Open Source Sound Effects
    this.sfx = {
      move: new Audio('/sounds/Move.mp3'),
      capture: new Audio('/sounds/Capture.mp3'),
      sword1: new Audio('/sounds/sword_swing.ogg'),
      sword2: new Audio('/sounds/sword_swing2.ogg'),
      armor1: new Audio('/sounds/armor_hit.ogg'),
      armor2: new Audio('/sounds/armor_hit2.ogg'),
      defeat: new Audio('/sounds/unit_defeat.ogg'),
      fanfare: new Audio('/sounds/victory_fanfare.ogg')
    };

    // Background War Theme
    this.bgm = new Audio('/sounds/arena_theme.ogg');
    this.bgm.loop = true;
    this.bgm.volume = 0.35;
  }

  toggleSFX(btn) {
    this.sfxEnabled = !this.sfxEnabled;
    if (btn) {
      btn.textContent = this.sfxEnabled ? '🔊 SFX: ON' : '🔇 SFX: OFF';
      btn.style.borderColor = this.sfxEnabled ? 'rgba(255, 215, 0, 0.6)' : '#334155';
    }
    return this.sfxEnabled;
  }

  toggleBGM(btn) {
    this.bgmEnabled = !this.bgmEnabled;
    if (this.bgmEnabled) {
      this.bgm.play().catch(() => {});
      if (btn) {
        btn.textContent = '🎵 BGM: ON';
        btn.style.borderColor = '#10b981';
        btn.style.color = '#10b981';
      }
    } else {
      this.bgm.pause();
      if (btn) {
        btn.textContent = '🎵 BGM: OFF';
        btn.style.borderColor = 'rgba(255, 215, 0, 0.35)';
        btn.style.color = '#cbd5e1';
      }
    }
    return this.bgmEnabled;
  }

  playSFX(type) {
    if (!this.sfxEnabled) return;
    try {
      if (type === 'move') {
        this.sfx.move.currentTime = 0;
        this.sfx.move.play().catch(() => {});
      } else if (type === 'capture') {
        this.sfx.capture.currentTime = 0;
        this.sfx.capture.play().catch(() => {});
      } else if (type === 'clash') {
        const sword = Math.random() > 0.5 ? this.sfx.sword1 : this.sfx.sword2;
        sword.currentTime = 0;
        sword.play().catch(() => {});
        setTimeout(() => {
          if (!this.sfxEnabled) return;
          const armor = Math.random() > 0.5 ? this.sfx.armor1 : this.sfx.armor2;
          armor.currentTime = 0;
          armor.play().catch(() => {});
        }, 90);
      } else if (type === 'defeat') {
        this.sfx.defeat.currentTime = 0;
        this.sfx.defeat.play().catch(() => {});
      } else if (type === 'fanfare') {
        this.sfx.fanfare.currentTime = 0;
        this.sfx.fanfare.play().catch(() => {});
      }
    } catch (e) {}
  }
}
