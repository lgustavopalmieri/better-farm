import { ChangeDetectionStrategy, Component, computed, inject } from '@angular/core';
import { TranslatePipe } from '@ngx-translate/core';
import { NzButtonModule } from 'ng-zorro-antd/button';
import { NzDropdownModule } from 'ng-zorro-antd/dropdown';
import { NzMenuModule } from 'ng-zorro-antd/menu';
import { LOCALE, LocaleStore } from '@/stores/locale.store';
import { Flag } from '@/ui/components/flag/flag';
import { LocaleOption } from './components/locale-option/locale-option';

const LOCALE_OPTIONS = [
  { locale: LOCALE.PT, label: 'locale-dropdown.pt', flag: 'br' },
  { locale: LOCALE.EN, label: 'locale-dropdown.en', flag: 'us' },
] as const;

@Component({
  selector: 'app-locale-dropdown',
  imports: [NzButtonModule, NzDropdownModule, NzMenuModule, TranslatePipe, Flag, LocaleOption],
  templateUrl: './locale-dropdown.html',
  styleUrl: './locale-dropdown.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class LocaleDropdown {
  protected readonly store = inject(LocaleStore);
  protected readonly options = LOCALE_OPTIONS;

  protected readonly currentFlag = computed(
    () => LOCALE_OPTIONS.find((option) => option.locale === this.store.locale())?.flag ?? 'br',
  );
}
