import { ChangeDetectionStrategy, Component, computed, inject, input } from '@angular/core';
import { TranslatePipe } from '@ngx-translate/core';
import { NzMenuModule } from 'ng-zorro-antd/menu';
import { type Locale, LocaleStore } from '@/stores/locale.store';
import { Flag } from '@/ui/components/flag/flag';

@Component({
  selector: 'app-locale-option',
  imports: [NzMenuModule, TranslatePipe, Flag],
  templateUrl: './locale-option.html',
  styleUrl: './locale-option.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class LocaleOption {
  private readonly store = inject(LocaleStore);

  readonly locale = input.required<Locale>();
  readonly label = input.required<string>();
  readonly flag = input.required<string>();

  protected readonly selected = computed(() => this.store.locale() === this.locale());

  protected select(): void {
    this.store.setLocale(this.locale());
  }
}
