import { ChangeDetectionStrategy, Component, computed, input } from '@angular/core';

@Component({
  selector: 'app-flag',
  templateUrl: './flag.html',
  styleUrl: './flag.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class Flag {
  readonly code = input.required<string>();
  readonly label = input('');

  protected readonly src = computed(() => `flags/${this.code()}.svg`);
}
