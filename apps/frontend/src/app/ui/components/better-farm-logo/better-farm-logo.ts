import { ChangeDetectionStrategy, Component, input } from '@angular/core';
import { BetterFarmMark } from '@/ui/components/better-farm-mark/better-farm-mark';

@Component({
  selector: 'app-better-farm-logo',
  imports: [BetterFarmMark],
  templateUrl: './better-farm-logo.html',
  styleUrl: './better-farm-logo.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class BetterFarmLogo {
  readonly height = input(24);
}
