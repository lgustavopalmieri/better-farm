import { Component, inject } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { LocaleStore } from '@/stores/locale.store';
import { ThemeStore } from '@/stores/theme.store';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet],
  templateUrl: './app.html',
  styleUrl: './app.scss',
})
export class App {
  protected readonly themeStore = inject(ThemeStore);
  protected readonly localeStore = inject(LocaleStore);
}
