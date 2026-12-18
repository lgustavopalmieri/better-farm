import { ChangeDetectionStrategy, Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { NzLayoutModule } from 'ng-zorro-antd/layout';
import { BetterFarmLogo } from '@/ui/components/better-farm-logo/better-farm-logo';
import { LocaleDropdown } from '@/ui/layout/components/locale-dropdown/locale-dropdown';
import { ThemeToggle } from '@/ui/layout/components/theme-toggle/theme-toggle';

@Component({
  selector: 'app-public-layout',
  imports: [RouterLink, NzLayoutModule, BetterFarmLogo, ThemeToggle, LocaleDropdown],
  templateUrl: './public-layout.html',
  styleUrl: './public-layout.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class PublicLayout {}
