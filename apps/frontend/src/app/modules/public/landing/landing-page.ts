import { ChangeDetectionStrategy, Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { TranslatePipe } from '@ngx-translate/core';
import { NzButtonModule } from 'ng-zorro-antd/button';
import { PublicLayout } from '@/ui/layout/public/public-layout';
import { Hero } from './components/hero/hero';

@Component({
  selector: 'app-landing-page',
  imports: [RouterLink, TranslatePipe, NzButtonModule, PublicLayout, Hero],
  templateUrl: './landing-page.html',
  styleUrl: './landing-page.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class LandingPage {}
