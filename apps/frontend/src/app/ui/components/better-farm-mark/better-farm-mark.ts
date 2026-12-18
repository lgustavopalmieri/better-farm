import { ChangeDetectionStrategy, Component, input } from '@angular/core';

@Component({
  selector: 'app-better-farm-mark',
  templateUrl: './better-farm-mark.html',
  styleUrl: './better-farm-mark.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class BetterFarmMark {
  readonly size = input(24);
}
